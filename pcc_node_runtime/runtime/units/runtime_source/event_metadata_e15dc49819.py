# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363537363635366537343566366436353734363136343631373436313566373437335f7334353736363536653734346536313734363937363635353037323666373036353732373437393566333233333338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_symbol_b76a7ca153(self):
        return self._cell(1)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(2)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(3)

    @property
    def _slot_writable_6ebd0a2e7f(self):
        return self._cell(4)

    @property
    def _slot_accessor_4fc565ab79(self):
        return self._cell(5)

    @property
    def _slot_known_7117fff2d0(self):
        return self._cell(6)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(7)

    @property
    def _slot_method_5b7e6bf2dc(self):
        return self._cell(8)

    @property
    def _slot_get_2998b3232d(self):
        return self._cell(9)

    @property
    def _slot_set_6ee0eb490f(self):
        return self._cell(10)

class Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363537363635366537343566366436353734363136343631373436313566373437335f73343537363635366537343465363137343639373636353533373936643632366636633566333433363333"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(1)

    @property
    def _slot_hasDescription_7f72b7d203(self):
        return self._cell(2)

def fn_t2p_rt_event_metadata_ts_eventNativeSymb_bfb2a22038(state):
    "Generated function: fn_t2p_rt_event_metadata_ts_eventNativeSymb_bfb2a22038"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "type", True)
                                local_t2p_l8487_7edc8f583b_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l8487_7edc8f583b_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kTarget", True)
                                local_t2p_l8488_8a4a4ba4fe_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l8488_8a4a4ba4fe_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kIsBeingDispatched", True)
                                local_t2p_l8489_0d55963ede_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l8489_0d55963ede_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kInPassiveListener", True)
                                local_t2p_l8490_b78b9d8c3f_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l8490_b78b9d8c3f_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kStop", True)
                                local_t2p_l8491_9f5979bfe2_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l8491_9f5979bfe2_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "detail", True)
                                local_t2p_l8492_25b2c9d7ee_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l8492_25b2c9d7ee_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kNewListener", True)
                                local_t2p_l8493_792749389b_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l8493_792749389b_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kRemoveListener", True)
                                local_t2p_l8494_1c2dde83e2_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l8494_1c2dde83e2_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("registry", "nodejs.internal.kHybridDispatch", True)
                                local_t2p_l8495_4a49b95622_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l8495_4a49b95622_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kCreateEvent", True)
                                local_t2p_l8496_e4fd7108a5_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l8496_e4fd7108a5_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("registry", "nodejs.event_target", True)
                                local_t2p_l8497_69fd2baae8_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l8497_69fd2baae8_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kIsNodeEventTarget", True)
                                local_t2p_l8498_069ae8e0df_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l8498_069ae8e0df_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kEvents", True)
                                local_t2p_l8499_6d9992c0ce_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l8499_6d9992c0ce_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kHandlers", True)
                                local_t2p_l8500_c64e0e8d25_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l8500_c64e0e8d25_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "events.maxEventTargetListeners", True)
                                local_t2p_l8501_dfa9de33a1_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l8501_dfa9de33a1_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "events.maxEventTargetListenersWarned", True)
                                local_t2p_l8502_f77a6a8610_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l8502_f77a6a8610_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kWeak", True)
                                local_t2p_l8503_1e5151020b_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l8503_1e5151020b_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kResistStopPropagation", True)
                                local_t2p_l8504_e3f12fe961_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l8504_e3f12fe961_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kIsNodeStyleListener", True)
                                local_t2p_l8505_c0f3a140a8_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l8505_c0f3a140a8_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "oninit", True)
                                local_t2p_l8506_c640f37467_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l8506_c640f37467_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "handle_onclose", True)
                                local_t2p_l8507_8dad477b2d_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l8507_8dad477b2d_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("registry", "nodejs.internal.kCurrentlyReceivingPorts", True)
                                local_t2p_l8508_e874088eb5_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l8508_e874088eb5_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("registry", "nodejs.util.inspect.custom", True)
                                local_t2p_l8509_63115b81af_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l8509_63115b81af_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("well-known", "toStringTag", True)
                                local_t2p_l8510_85b798d5ea_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l8510_85b798d5ea_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "kRemoveWeakListenerHelper", True)
                                local_t2p_l8511_8ad6b59d84_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l8511_8ad6b59d84_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "messaging_clone_symbol", True)
                                local_t2p_l8512_57186ca334_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l8512_57186ca334_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_event_metadata_ts_EventNativeSymb_6a2f8c0c5e("unique", "messaging_deserialize_symbol", True)
                                local_t2p_l8513_26d811b98c_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l8513_26d811b98c_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        value_136 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135], 27))
                        local_t2p_l8514_e98cad5c3a_136 = _roots.bind(_Cell(value_136))
                    value_138 = _roots.keep(local_t2p_l8514_e98cad5c3a_136)
                    value_139 = _roots.keep(value_138)
                _roots.operands[0].append(value_139)
                return value_139
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_metadata_ts_eventNativeSlot_8a742e7b3a(state, local_t2p_l8515_295a7febc7_0) -> float:
    "Generated function: fn_t2p_rt_event_metadata_ts_eventNativeSlot_8a742e7b3a"
    with state._heap.frame(state, (local_t2p_l8515_295a7febc7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8515_295a7febc7_0.get()
                value_3 = value_2 == "type"
                if value_3:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8515_295a7febc7_0.get()
                value_5 = value_4 == "target"
                if value_5:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l8515_295a7febc7_0.get()
                value_7 = value_6 == "dispatching"
                if value_7:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l8515_295a7febc7_0.get()
                value_9 = value_8 == "passive"
                if value_9:
                    try:
                        return 3.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8515_295a7febc7_0.get()
                value_11 = value_10 == "immediate"
                if value_11:
                    try:
                        return 4.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8515_295a7febc7_0.get()
                value_13 = value_12 == "detail"
                if value_13:
                    try:
                        return 5.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8515_295a7febc7_0.get()
                value_15 = value_14 == "target_new"
                if value_15:
                    try:
                        return 6.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8515_295a7febc7_0.get()
                value_17 = value_16 == "target_remove"
                if value_17:
                    try:
                        return 7.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l8515_295a7febc7_0.get()
                value_19 = value_18 == "target_hybrid"
                if value_19:
                    try:
                        return 8.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l8515_295a7febc7_0.get()
                value_21 = value_20 == "target_create"
                if value_21:
                    try:
                        return 9.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l8515_295a7febc7_0.get()
                value_23 = value_22 == "target_brand"
                if value_23:
                    try:
                        return 10.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l8515_295a7febc7_0.get()
                value_25 = value_24 == "node_target_brand"
                if value_25:
                    try:
                        return 11.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l8515_295a7febc7_0.get()
                value_27 = value_26 == "target_events"
                if value_27:
                    try:
                        return 12.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l8515_295a7febc7_0.get()
                value_29 = value_28 == "target_handlers"
                if value_29:
                    try:
                        return 13.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_30 = local_t2p_l8515_295a7febc7_0.get()
                value_31 = value_30 == "target_max"
                if value_31:
                    try:
                        return 14.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l8515_295a7febc7_0.get()
                value_33 = value_32 == "target_warned"
                if value_33:
                    try:
                        return 15.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l8515_295a7febc7_0.get()
                value_35 = value_34 == "target_weak"
                if value_35:
                    try:
                        return 16.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_36 = local_t2p_l8515_295a7febc7_0.get()
                value_37 = value_36 == "target_resist"
                if value_37:
                    try:
                        return 17.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l8515_295a7febc7_0.get()
                value_39 = value_38 == "target_node_style"
                if value_39:
                    try:
                        return 18.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l8515_295a7febc7_0.get()
                value_41 = value_40 == "port_init"
                if value_41:
                    try:
                        return 19.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = local_t2p_l8515_295a7febc7_0.get()
                value_43 = value_42 == "port_close"
                if value_43:
                    try:
                        return 20.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l8515_295a7febc7_0.get()
                value_45 = value_44 == "port_receiving"
                if value_45:
                    try:
                        return 21.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_46 = -(1.0)
                return value_46
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_metadata_ts_eventNativeFunc_1faf5d81a2(state, local_t2p_l8516_f76a11b875_0) -> str:
    "Generated function: fn_t2p_rt_event_metadata_ts_eventNativeFunc_1faf5d81a2"
    with state._heap.frame(state, (local_t2p_l8516_f76a11b875_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8516_f76a11b875_0.get()
                value_3 = value_2 == "EventTarget.abortCallback"
                if value_3:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8516_f76a11b875_0.get()
                value_5 = value_4 == "DOMException.invalidThis.toString"
                if value_5:
                    try:
                        return "value"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l8516_f76a11b875_0.get()
                value_7 = value_6 == "MessagePort.eventHandler"
                if value_7:
                    try:
                        return "eventHandler"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l8516_f76a11b875_0.get()
                value_9 = value_8 == "MessagePort.compat.newListener"
                if value_9:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8516_f76a11b875_0.get()
                value_11 = value_10 == "MessagePort.compat.removeListener"
                if value_11:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8516_f76a11b875_0.get()
                value_13 = value_12 == "Event"
                if value_13:
                    try:
                        return "Event"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8516_f76a11b875_0.get()
                value_15 = value_14 == "Event.prototype.constructor"
                if value_15:
                    try:
                        return "Event"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8516_f76a11b875_0.get()
                value_17 = value_16 == "Event.prototype.initEvent"
                if value_17:
                    try:
                        return "initEvent"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l8516_f76a11b875_0.get()
                value_19 = value_18 == "Event.prototype.stopImmediatePropagation"
                if value_19:
                    try:
                        return "stopImmediatePropagation"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l8516_f76a11b875_0.get()
                value_21 = value_20 == "Event.prototype.preventDefault"
                if value_21:
                    try:
                        return "preventDefault"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l8516_f76a11b875_0.get()
                value_23 = value_22 == "Event.prototype.target:get"
                if value_23:
                    try:
                        return "get target"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l8516_f76a11b875_0.get()
                value_25 = value_24 == "Event.prototype.currentTarget:get"
                if value_25:
                    try:
                        return "get currentTarget"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l8516_f76a11b875_0.get()
                value_27 = value_26 == "Event.prototype.srcElement:get"
                if value_27:
                    try:
                        return "get srcElement"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l8516_f76a11b875_0.get()
                value_29 = value_28 == "Event.prototype.type:get"
                if value_29:
                    try:
                        return "get type"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_30 = local_t2p_l8516_f76a11b875_0.get()
                value_31 = value_30 == "Event.prototype.cancelable:get"
                if value_31:
                    try:
                        return "get cancelable"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l8516_f76a11b875_0.get()
                value_33 = value_32 == "Event.prototype.defaultPrevented:get"
                if value_33:
                    try:
                        return "get defaultPrevented"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l8516_f76a11b875_0.get()
                value_35 = value_34 == "Event.prototype.timeStamp:get"
                if value_35:
                    try:
                        return "get timeStamp"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_36 = local_t2p_l8516_f76a11b875_0.get()
                value_37 = value_36 == "Event.prototype.composedPath"
                if value_37:
                    try:
                        return "composedPath"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l8516_f76a11b875_0.get()
                value_39 = value_38 == "Event.prototype.returnValue:get"
                if value_39:
                    try:
                        return "get returnValue"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l8516_f76a11b875_0.get()
                value_41 = value_40 == "Event.prototype.returnValue:set"
                if value_41:
                    try:
                        return "set returnValue"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = local_t2p_l8516_f76a11b875_0.get()
                value_43 = value_42 == "Event.prototype.bubbles:get"
                if value_43:
                    try:
                        return "get bubbles"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l8516_f76a11b875_0.get()
                value_45 = value_44 == "Event.prototype.composed:get"
                if value_45:
                    try:
                        return "get composed"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_46 = local_t2p_l8516_f76a11b875_0.get()
                value_47 = value_46 == "Event.prototype.eventPhase:get"
                if value_47:
                    try:
                        return "get eventPhase"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_48 = local_t2p_l8516_f76a11b875_0.get()
                value_49 = value_48 == "Event.prototype.cancelBubble:get"
                if value_49:
                    try:
                        return "get cancelBubble"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_50 = local_t2p_l8516_f76a11b875_0.get()
                value_51 = value_50 == "Event.prototype.cancelBubble:set"
                if value_51:
                    try:
                        return "set cancelBubble"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_52 = local_t2p_l8516_f76a11b875_0.get()
                value_53 = value_52 == "Event.prototype.stopPropagation"
                if value_53:
                    try:
                        return "stopPropagation"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_54 = local_t2p_l8516_f76a11b875_0.get()
                value_55 = value_54 == "Event.prototype.isTrusted:get"
                if value_55:
                    try:
                        return "get isTrusted"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_56 = local_t2p_l8516_f76a11b875_0.get()
                value_57 = value_56 == "Event.prototype.nodejs.util.inspect.custom"
                if value_57:
                    try:
                        return "[nodejs.util.inspect.custom]"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_58 = local_t2p_l8516_f76a11b875_0.get()
                value_59 = value_58 == "CustomEvent"
                if value_59:
                    try:
                        return "CustomEvent"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_60 = local_t2p_l8516_f76a11b875_0.get()
                value_61 = value_60 == "CustomEvent.prototype.constructor"
                if value_61:
                    try:
                        return "CustomEvent"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = local_t2p_l8516_f76a11b875_0.get()
                value_63 = value_62 == "CustomEvent.prototype.detail:get"
                if value_63:
                    try:
                        return "get detail"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_64 = local_t2p_l8516_f76a11b875_0.get()
                value_65 = value_64 == "MessageEvent"
                if value_65:
                    try:
                        return "MessageEvent"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = local_t2p_l8516_f76a11b875_0.get()
                value_67 = value_66 == "MessageEvent.prototype.constructor"
                if value_67:
                    try:
                        return "MessageEvent"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_68 = local_t2p_l8516_f76a11b875_0.get()
                value_69 = value_68 == "MessageEvent.prototype.data:get"
                if value_69:
                    try:
                        return "get data"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_70 = local_t2p_l8516_f76a11b875_0.get()
                value_71 = value_70 == "MessageEvent.prototype.origin:get"
                if value_71:
                    try:
                        return "get origin"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_72 = local_t2p_l8516_f76a11b875_0.get()
                value_73 = value_72 == "MessageEvent.prototype.lastEventId:get"
                if value_73:
                    try:
                        return "get lastEventId"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_74 = local_t2p_l8516_f76a11b875_0.get()
                value_75 = value_74 == "MessageEvent.prototype.source:get"
                if value_75:
                    try:
                        return "get source"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_76 = local_t2p_l8516_f76a11b875_0.get()
                value_77 = value_76 == "MessageEvent.prototype.ports:get"
                if value_77:
                    try:
                        return "get ports"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_78 = local_t2p_l8516_f76a11b875_0.get()
                value_79 = value_78 == "MessageEvent.prototype.initMessageEvent"
                if value_79:
                    try:
                        return "initMessageEvent"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_80 = local_t2p_l8516_f76a11b875_0.get()
                value_81 = value_80 == "EventTarget"
                if value_81:
                    try:
                        return "EventTarget"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_82 = local_t2p_l8516_f76a11b875_0.get()
                value_83 = value_82 == "EventTarget.prototype.constructor"
                if value_83:
                    try:
                        return "EventTarget"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_84 = local_t2p_l8516_f76a11b875_0.get()
                value_85 = value_84 == "EventTarget.prototype.addEventListener"
                if value_85:
                    try:
                        return "addEventListener"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_86 = local_t2p_l8516_f76a11b875_0.get()
                value_87 = value_86 == "EventTarget.prototype.removeEventListener"
                if value_87:
                    try:
                        return "removeEventListener"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_88 = local_t2p_l8516_f76a11b875_0.get()
                value_89 = value_88 == "EventTarget.prototype.dispatchEvent"
                if value_89:
                    try:
                        return "dispatchEvent"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_90 = local_t2p_l8516_f76a11b875_0.get()
                value_91 = value_90 == "EventTarget.prototype.kNewListener"
                if value_91:
                    try:
                        return "[kNewListener]"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_92 = local_t2p_l8516_f76a11b875_0.get()
                value_93 = value_92 == "EventTarget.prototype.kRemoveListener"
                if value_93:
                    try:
                        return "[kRemoveListener]"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_94 = local_t2p_l8516_f76a11b875_0.get()
                value_95 = value_94 == "EventTarget.prototype.kRemoveWeakListenerHelper"
                if value_95:
                    try:
                        return "[kRemoveWeakListenerHelper]"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_96 = local_t2p_l8516_f76a11b875_0.get()
                value_97 = value_96 == "EventTarget.prototype.nodejs.internal.kHybridDispatch"
                if value_97:
                    try:
                        return "[nodejs.internal.kHybridDispatch]"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_98 = local_t2p_l8516_f76a11b875_0.get()
                value_99 = value_98 == "EventTarget.prototype.kCreateEvent"
                if value_99:
                    try:
                        return "[kCreateEvent]"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_100 = local_t2p_l8516_f76a11b875_0.get()
                value_101 = value_100 == "EventTarget.prototype.nodejs.util.inspect.custom"
                if value_101:
                    try:
                        return "[nodejs.util.inspect.custom]"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_102 = local_t2p_l8516_f76a11b875_0.get()
                value_103 = value_102 == "NodeEventTarget"
                if value_103:
                    try:
                        return "NodeEventTarget"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_104 = local_t2p_l8516_f76a11b875_0.get()
                value_105 = value_104 == "NodeEventTarget.prototype.constructor"
                if value_105:
                    try:
                        return "NodeEventTarget"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_106 = local_t2p_l8516_f76a11b875_0.get()
                value_107 = value_106 == "NodeEventTarget.prototype.setMaxListeners"
                if value_107:
                    try:
                        return "setMaxListeners"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_108 = local_t2p_l8516_f76a11b875_0.get()
                value_109 = value_108 == "NodeEventTarget.prototype.getMaxListeners"
                if value_109:
                    try:
                        return "getMaxListeners"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_110 = local_t2p_l8516_f76a11b875_0.get()
                value_111 = value_110 == "NodeEventTarget.prototype.eventNames"
                if value_111:
                    try:
                        return "eventNames"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_112 = local_t2p_l8516_f76a11b875_0.get()
                value_113 = value_112 == "NodeEventTarget.prototype.listenerCount"
                if value_113:
                    try:
                        return "listenerCount"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_114 = local_t2p_l8516_f76a11b875_0.get()
                value_115 = value_114 == "NodeEventTarget.prototype.off"
                if value_115:
                    try:
                        return "off"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_116 = local_t2p_l8516_f76a11b875_0.get()
                value_117 = value_116 == "NodeEventTarget.prototype.removeListener"
                if value_117:
                    try:
                        return "removeListener"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_118 = local_t2p_l8516_f76a11b875_0.get()
                value_119 = value_118 == "NodeEventTarget.prototype.on"
                if value_119:
                    try:
                        return "on"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_120 = local_t2p_l8516_f76a11b875_0.get()
                value_121 = value_120 == "NodeEventTarget.prototype.addListener"
                if value_121:
                    try:
                        return "addListener"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_122 = local_t2p_l8516_f76a11b875_0.get()
                value_123 = value_122 == "NodeEventTarget.prototype.emit"
                if value_123:
                    try:
                        return "emit"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_124 = local_t2p_l8516_f76a11b875_0.get()
                value_125 = value_124 == "NodeEventTarget.prototype.once"
                if value_125:
                    try:
                        return "once"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_126 = local_t2p_l8516_f76a11b875_0.get()
                value_127 = value_126 == "NodeEventTarget.prototype.removeAllListeners"
                if value_127:
                    try:
                        return "removeAllListeners"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_128 = local_t2p_l8516_f76a11b875_0.get()
                value_129 = value_128 == "DOMException"
                if value_129:
                    try:
                        return "DOMException"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_130 = local_t2p_l8516_f76a11b875_0.get()
                value_131 = value_130 == "DOMException.prototype.constructor"
                if value_131:
                    try:
                        return "DOMException"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_132 = local_t2p_l8516_f76a11b875_0.get()
                value_133 = value_132 == "DOMException.prototype.name:get"
                if value_133:
                    try:
                        return "get name"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_134 = local_t2p_l8516_f76a11b875_0.get()
                value_135 = value_134 == "DOMException.prototype.message:get"
                if value_135:
                    try:
                        return "get message"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_136 = local_t2p_l8516_f76a11b875_0.get()
                value_137 = value_136 == "DOMException.prototype.code:get"
                if value_137:
                    try:
                        return "get code"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_138 = local_t2p_l8516_f76a11b875_0.get()
                value_139 = value_138 == "DOMException.prototype.messaging_clone_symbol"
                if value_139:
                    try:
                        return "[messaging_clone_symbol]"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_140 = local_t2p_l8516_f76a11b875_0.get()
                value_141 = value_140 == "DOMException.prototype.messaging_deserialize_symbol"
                if value_141:
                    try:
                        return "[messaging_deserialize_symbol]"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_142 = local_t2p_l8516_f76a11b875_0.get()
                value_143 = value_142 == "DOMException.instance.stack:get"
                if value_143:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_144 = local_t2p_l8516_f76a11b875_0.get()
                value_145 = value_144 == "DOMException.instance.stack:set"
                if value_145:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_146 = local_t2p_l8516_f76a11b875_0.get()
                value_147 = value_146 == "MessageChannel"
                if value_147:
                    try:
                        return "MessageChannel"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_148 = local_t2p_l8516_f76a11b875_0.get()
                value_149 = value_148 == "MessageChannel.prototype.constructor"
                if value_149:
                    try:
                        return "MessageChannel"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_150 = local_t2p_l8516_f76a11b875_0.get()
                value_151 = value_150 == "MessagePort"
                if value_151:
                    try:
                        return "MessagePort"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_152 = local_t2p_l8516_f76a11b875_0.get()
                value_153 = value_152 == "MessagePort.prototype.postMessage"
                if value_153:
                    try:
                        return "postMessage"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_154 = local_t2p_l8516_f76a11b875_0.get()
                value_155 = value_154 == "MessagePort.prototype.start"
                if value_155:
                    try:
                        return "start"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_156 = local_t2p_l8516_f76a11b875_0.get()
                value_157 = value_156 == "MessagePort.prototype.constructor"
                if value_157:
                    try:
                        return "MessagePort"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_158 = local_t2p_l8516_f76a11b875_0.get()
                value_159 = value_158 == "MessagePort.prototype.ref"
                if value_159:
                    try:
                        return "ref"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_160 = local_t2p_l8516_f76a11b875_0.get()
                value_161 = value_160 == "MessagePort.prototype.unref"
                if value_161:
                    try:
                        return "unref"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_162 = local_t2p_l8516_f76a11b875_0.get()
                value_163 = value_162 == "MessagePort.prototype.hasRef"
                if value_163:
                    try:
                        return "hasRef"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_164 = local_t2p_l8516_f76a11b875_0.get()
                value_165 = value_164 == "MessagePort.prototype.onmessage:get"
                if value_165:
                    try:
                        return "get onmessage"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_166 = local_t2p_l8516_f76a11b875_0.get()
                value_167 = value_166 == "MessagePort.prototype.onmessage:set"
                if value_167:
                    try:
                        return "set onmessage"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_168 = local_t2p_l8516_f76a11b875_0.get()
                value_169 = value_168 == "MessagePort.prototype.onmessageerror:get"
                if value_169:
                    try:
                        return "get onmessageerror"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_170 = local_t2p_l8516_f76a11b875_0.get()
                value_171 = value_170 == "MessagePort.prototype.onmessageerror:set"
                if value_171:
                    try:
                        return "set onmessageerror"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_172 = local_t2p_l8516_f76a11b875_0.get()
                value_173 = value_172 == "MessagePort.prototype.close"
                if value_173:
                    try:
                        return "close"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_174 = local_t2p_l8516_f76a11b875_0.get()
                value_175 = value_174 == "MessagePort.prototype.kCreateEvent"
                if value_175:
                    try:
                        return "[kCreateEvent]"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_176 = local_t2p_l8516_f76a11b875_0.get()
                value_177 = value_176 == "MessagePort.prototype.oninit"
                if value_177:
                    try:
                        return "oninit"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_178 = local_t2p_l8516_f76a11b875_0.get()
                value_179 = value_178 == "MessagePort.prototype.handle_onclose"
                if value_179:
                    try:
                        return "onclose"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_180 = local_t2p_l8516_f76a11b875_0.get()
                value_181 = value_180 == "MessagePort.prototype.nodejs.util.inspect.custom"
                if value_181:
                    try:
                        return "inspect"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_182 = local_t2p_l8516_f76a11b875_0.get()
                value_183 = value_182 == "MessagePort.instance.kNewListener"
                if value_183:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_184 = local_t2p_l8516_f76a11b875_0.get()
                value_185 = value_184 == "MessagePort.instance.kRemoveListener"
                if value_185:
                    try:
                        return ""
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_186 = local_t2p_l8516_f76a11b875_0.get()
                value_187 = value_186 == "MessagePortCloseEvent"
                if value_187:
                    try:
                        return "MessagePortCloseEvent"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_188 = local_t2p_l8516_f76a11b875_0.get()
                value_189 = value_188 == "MessagePortCloseEvent.prototype.constructor"
                if value_189:
                    try:
                        return "MessagePortCloseEvent"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_metadata_ts_eventNativeFunc_9412479164(state, local_t2p_l8517_8d919aa13b_0) -> bool:
    "Generated function: fn_t2p_rt_event_metadata_ts_eventNativeFunc_9412479164"
    with state._heap.frame(state, (local_t2p_l8517_8d919aa13b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8517_8d919aa13b_0.get()
                value_3 = value_2 == "EventTarget.abortCallback"
                if value_3:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8517_8d919aa13b_0.get()
                value_5 = value_4 == "DOMException.invalidThis.toString"
                if value_5:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l8517_8d919aa13b_0.get()
                value_7 = value_6 == "MessagePort.eventHandler"
                if value_7:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l8517_8d919aa13b_0.get()
                value_9 = value_8 == "MessagePort.compat.newListener"
                if value_9:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8517_8d919aa13b_0.get()
                value_11 = value_10 == "MessagePort.compat.removeListener"
                if value_11:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8517_8d919aa13b_0.get()
                value_13 = value_12 == "Event"
                if value_13:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8517_8d919aa13b_0.get()
                value_15 = value_14 == "Event.prototype.constructor"
                if value_15:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8517_8d919aa13b_0.get()
                value_17 = value_16 == "Event.prototype.initEvent"
                if value_17:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l8517_8d919aa13b_0.get()
                value_19 = value_18 == "Event.prototype.stopImmediatePropagation"
                if value_19:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l8517_8d919aa13b_0.get()
                value_21 = value_20 == "Event.prototype.preventDefault"
                if value_21:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l8517_8d919aa13b_0.get()
                value_23 = value_22 == "Event.prototype.target:get"
                if value_23:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l8517_8d919aa13b_0.get()
                value_25 = value_24 == "Event.prototype.currentTarget:get"
                if value_25:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l8517_8d919aa13b_0.get()
                value_27 = value_26 == "Event.prototype.srcElement:get"
                if value_27:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l8517_8d919aa13b_0.get()
                value_29 = value_28 == "Event.prototype.type:get"
                if value_29:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_30 = local_t2p_l8517_8d919aa13b_0.get()
                value_31 = value_30 == "Event.prototype.cancelable:get"
                if value_31:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l8517_8d919aa13b_0.get()
                value_33 = value_32 == "Event.prototype.defaultPrevented:get"
                if value_33:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l8517_8d919aa13b_0.get()
                value_35 = value_34 == "Event.prototype.timeStamp:get"
                if value_35:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_36 = local_t2p_l8517_8d919aa13b_0.get()
                value_37 = value_36 == "Event.prototype.composedPath"
                if value_37:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l8517_8d919aa13b_0.get()
                value_39 = value_38 == "Event.prototype.returnValue:get"
                if value_39:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l8517_8d919aa13b_0.get()
                value_41 = value_40 == "Event.prototype.returnValue:set"
                if value_41:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = local_t2p_l8517_8d919aa13b_0.get()
                value_43 = value_42 == "Event.prototype.bubbles:get"
                if value_43:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l8517_8d919aa13b_0.get()
                value_45 = value_44 == "Event.prototype.composed:get"
                if value_45:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_46 = local_t2p_l8517_8d919aa13b_0.get()
                value_47 = value_46 == "Event.prototype.eventPhase:get"
                if value_47:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_48 = local_t2p_l8517_8d919aa13b_0.get()
                value_49 = value_48 == "Event.prototype.cancelBubble:get"
                if value_49:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_50 = local_t2p_l8517_8d919aa13b_0.get()
                value_51 = value_50 == "Event.prototype.cancelBubble:set"
                if value_51:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_52 = local_t2p_l8517_8d919aa13b_0.get()
                value_53 = value_52 == "Event.prototype.stopPropagation"
                if value_53:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_54 = local_t2p_l8517_8d919aa13b_0.get()
                value_55 = value_54 == "Event.prototype.isTrusted:get"
                if value_55:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_56 = local_t2p_l8517_8d919aa13b_0.get()
                value_57 = value_56 == "Event.prototype.nodejs.util.inspect.custom"
                if value_57:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_58 = local_t2p_l8517_8d919aa13b_0.get()
                value_59 = value_58 == "CustomEvent"
                if value_59:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_60 = local_t2p_l8517_8d919aa13b_0.get()
                value_61 = value_60 == "CustomEvent.prototype.constructor"
                if value_61:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = local_t2p_l8517_8d919aa13b_0.get()
                value_63 = value_62 == "CustomEvent.prototype.detail:get"
                if value_63:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_64 = local_t2p_l8517_8d919aa13b_0.get()
                value_65 = value_64 == "MessageEvent"
                if value_65:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = local_t2p_l8517_8d919aa13b_0.get()
                value_67 = value_66 == "MessageEvent.prototype.constructor"
                if value_67:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_68 = local_t2p_l8517_8d919aa13b_0.get()
                value_69 = value_68 == "MessageEvent.prototype.data:get"
                if value_69:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_70 = local_t2p_l8517_8d919aa13b_0.get()
                value_71 = value_70 == "MessageEvent.prototype.origin:get"
                if value_71:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_72 = local_t2p_l8517_8d919aa13b_0.get()
                value_73 = value_72 == "MessageEvent.prototype.lastEventId:get"
                if value_73:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_74 = local_t2p_l8517_8d919aa13b_0.get()
                value_75 = value_74 == "MessageEvent.prototype.source:get"
                if value_75:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_76 = local_t2p_l8517_8d919aa13b_0.get()
                value_77 = value_76 == "MessageEvent.prototype.ports:get"
                if value_77:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_78 = local_t2p_l8517_8d919aa13b_0.get()
                value_79 = value_78 == "MessageEvent.prototype.initMessageEvent"
                if value_79:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_80 = local_t2p_l8517_8d919aa13b_0.get()
                value_81 = value_80 == "EventTarget"
                if value_81:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_82 = local_t2p_l8517_8d919aa13b_0.get()
                value_83 = value_82 == "EventTarget.prototype.constructor"
                if value_83:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_84 = local_t2p_l8517_8d919aa13b_0.get()
                value_85 = value_84 == "EventTarget.prototype.addEventListener"
                if value_85:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_86 = local_t2p_l8517_8d919aa13b_0.get()
                value_87 = value_86 == "EventTarget.prototype.removeEventListener"
                if value_87:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_88 = local_t2p_l8517_8d919aa13b_0.get()
                value_89 = value_88 == "EventTarget.prototype.dispatchEvent"
                if value_89:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_90 = local_t2p_l8517_8d919aa13b_0.get()
                value_91 = value_90 == "EventTarget.prototype.kNewListener"
                if value_91:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_92 = local_t2p_l8517_8d919aa13b_0.get()
                value_93 = value_92 == "EventTarget.prototype.kRemoveListener"
                if value_93:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_94 = local_t2p_l8517_8d919aa13b_0.get()
                value_95 = value_94 == "EventTarget.prototype.kRemoveWeakListenerHelper"
                if value_95:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_96 = local_t2p_l8517_8d919aa13b_0.get()
                value_97 = value_96 == "EventTarget.prototype.nodejs.internal.kHybridDispatch"
                if value_97:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_98 = local_t2p_l8517_8d919aa13b_0.get()
                value_99 = value_98 == "EventTarget.prototype.kCreateEvent"
                if value_99:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_100 = local_t2p_l8517_8d919aa13b_0.get()
                value_101 = value_100 == "EventTarget.prototype.nodejs.util.inspect.custom"
                if value_101:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_102 = local_t2p_l8517_8d919aa13b_0.get()
                value_103 = value_102 == "NodeEventTarget"
                if value_103:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_104 = local_t2p_l8517_8d919aa13b_0.get()
                value_105 = value_104 == "NodeEventTarget.prototype.constructor"
                if value_105:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_106 = local_t2p_l8517_8d919aa13b_0.get()
                value_107 = value_106 == "NodeEventTarget.prototype.setMaxListeners"
                if value_107:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_108 = local_t2p_l8517_8d919aa13b_0.get()
                value_109 = value_108 == "NodeEventTarget.prototype.getMaxListeners"
                if value_109:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_110 = local_t2p_l8517_8d919aa13b_0.get()
                value_111 = value_110 == "NodeEventTarget.prototype.eventNames"
                if value_111:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_112 = local_t2p_l8517_8d919aa13b_0.get()
                value_113 = value_112 == "NodeEventTarget.prototype.listenerCount"
                if value_113:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_114 = local_t2p_l8517_8d919aa13b_0.get()
                value_115 = value_114 == "NodeEventTarget.prototype.off"
                if value_115:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_116 = local_t2p_l8517_8d919aa13b_0.get()
                value_117 = value_116 == "NodeEventTarget.prototype.removeListener"
                if value_117:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_118 = local_t2p_l8517_8d919aa13b_0.get()
                value_119 = value_118 == "NodeEventTarget.prototype.on"
                if value_119:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_120 = local_t2p_l8517_8d919aa13b_0.get()
                value_121 = value_120 == "NodeEventTarget.prototype.addListener"
                if value_121:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_122 = local_t2p_l8517_8d919aa13b_0.get()
                value_123 = value_122 == "NodeEventTarget.prototype.emit"
                if value_123:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_124 = local_t2p_l8517_8d919aa13b_0.get()
                value_125 = value_124 == "NodeEventTarget.prototype.once"
                if value_125:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_126 = local_t2p_l8517_8d919aa13b_0.get()
                value_127 = value_126 == "NodeEventTarget.prototype.removeAllListeners"
                if value_127:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_128 = local_t2p_l8517_8d919aa13b_0.get()
                value_129 = value_128 == "DOMException"
                if value_129:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_130 = local_t2p_l8517_8d919aa13b_0.get()
                value_131 = value_130 == "DOMException.prototype.constructor"
                if value_131:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_132 = local_t2p_l8517_8d919aa13b_0.get()
                value_133 = value_132 == "DOMException.prototype.name:get"
                if value_133:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_134 = local_t2p_l8517_8d919aa13b_0.get()
                value_135 = value_134 == "DOMException.prototype.message:get"
                if value_135:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_136 = local_t2p_l8517_8d919aa13b_0.get()
                value_137 = value_136 == "DOMException.prototype.code:get"
                if value_137:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_138 = local_t2p_l8517_8d919aa13b_0.get()
                value_139 = value_138 == "DOMException.prototype.messaging_clone_symbol"
                if value_139:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_140 = local_t2p_l8517_8d919aa13b_0.get()
                value_141 = value_140 == "DOMException.prototype.messaging_deserialize_symbol"
                if value_141:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_142 = local_t2p_l8517_8d919aa13b_0.get()
                value_143 = value_142 == "DOMException.instance.stack:get"
                if value_143:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_144 = local_t2p_l8517_8d919aa13b_0.get()
                value_145 = value_144 == "DOMException.instance.stack:set"
                if value_145:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_146 = local_t2p_l8517_8d919aa13b_0.get()
                value_147 = value_146 == "MessageChannel"
                if value_147:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_148 = local_t2p_l8517_8d919aa13b_0.get()
                value_149 = value_148 == "MessageChannel.prototype.constructor"
                if value_149:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_150 = local_t2p_l8517_8d919aa13b_0.get()
                value_151 = value_150 == "MessagePort"
                if value_151:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_152 = local_t2p_l8517_8d919aa13b_0.get()
                value_153 = value_152 == "MessagePort.prototype.postMessage"
                if value_153:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_154 = local_t2p_l8517_8d919aa13b_0.get()
                value_155 = value_154 == "MessagePort.prototype.start"
                if value_155:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_156 = local_t2p_l8517_8d919aa13b_0.get()
                value_157 = value_156 == "MessagePort.prototype.constructor"
                if value_157:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_158 = local_t2p_l8517_8d919aa13b_0.get()
                value_159 = value_158 == "MessagePort.prototype.ref"
                if value_159:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_160 = local_t2p_l8517_8d919aa13b_0.get()
                value_161 = value_160 == "MessagePort.prototype.unref"
                if value_161:
                    try:
                        return False
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_162 = local_t2p_l8517_8d919aa13b_0.get()
                value_163 = value_162 == "MessagePort.prototype.hasRef"
                if value_163:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_164 = local_t2p_l8517_8d919aa13b_0.get()
                value_165 = value_164 == "MessagePort.prototype.onmessage:get"
                if value_165:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_166 = local_t2p_l8517_8d919aa13b_0.get()
                value_167 = value_166 == "MessagePort.prototype.onmessage:set"
                if value_167:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_168 = local_t2p_l8517_8d919aa13b_0.get()
                value_169 = value_168 == "MessagePort.prototype.onmessageerror:get"
                if value_169:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_170 = local_t2p_l8517_8d919aa13b_0.get()
                value_171 = value_170 == "MessagePort.prototype.onmessageerror:set"
                if value_171:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_172 = local_t2p_l8517_8d919aa13b_0.get()
                value_173 = value_172 == "MessagePort.prototype.close"
                if value_173:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_174 = local_t2p_l8517_8d919aa13b_0.get()
                value_175 = value_174 == "MessagePort.prototype.kCreateEvent"
                if value_175:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_176 = local_t2p_l8517_8d919aa13b_0.get()
                value_177 = value_176 == "MessagePort.prototype.oninit"
                if value_177:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_178 = local_t2p_l8517_8d919aa13b_0.get()
                value_179 = value_178 == "MessagePort.prototype.handle_onclose"
                if value_179:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_180 = local_t2p_l8517_8d919aa13b_0.get()
                value_181 = value_180 == "MessagePort.prototype.nodejs.util.inspect.custom"
                if value_181:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_182 = local_t2p_l8517_8d919aa13b_0.get()
                value_183 = value_182 == "MessagePort.instance.kNewListener"
                if value_183:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_184 = local_t2p_l8517_8d919aa13b_0.get()
                value_185 = value_184 == "MessagePort.instance.kRemoveListener"
                if value_185:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_186 = local_t2p_l8517_8d919aa13b_0.get()
                value_187 = value_186 == "MessagePortCloseEvent"
                if value_187:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_188 = local_t2p_l8517_8d919aa13b_0.get()
                value_189 = value_188 == "MessagePortCloseEvent.prototype.constructor"
                if value_189:
                    try:
                        return True
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                return False
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_metadata_ts_eventNativeFunc_bb6bf533cf(state, local_t2p_l8518_de75b18ee6_0) -> float:
    "Generated function: fn_t2p_rt_event_metadata_ts_eventNativeFunc_bb6bf533cf"
    with state._heap.frame(state, (local_t2p_l8518_de75b18ee6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8518_de75b18ee6_0.get()
                value_3 = value_2 == "EventTarget.abortCallback"
                if value_3:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8518_de75b18ee6_0.get()
                value_5 = value_4 == "DOMException.invalidThis.toString"
                if value_5:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l8518_de75b18ee6_0.get()
                value_7 = value_6 == "MessagePort.eventHandler"
                if value_7:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l8518_de75b18ee6_0.get()
                value_9 = value_8 == "MessagePort.compat.newListener"
                if value_9:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8518_de75b18ee6_0.get()
                value_11 = value_10 == "MessagePort.compat.removeListener"
                if value_11:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8518_de75b18ee6_0.get()
                value_13 = value_12 == "Event"
                if value_13:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8518_de75b18ee6_0.get()
                value_15 = value_14 == "Event.prototype.constructor"
                if value_15:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8518_de75b18ee6_0.get()
                value_17 = value_16 == "Event.prototype.initEvent"
                if value_17:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l8518_de75b18ee6_0.get()
                value_19 = value_18 == "Event.prototype.stopImmediatePropagation"
                if value_19:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l8518_de75b18ee6_0.get()
                value_21 = value_20 == "Event.prototype.preventDefault"
                if value_21:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l8518_de75b18ee6_0.get()
                value_23 = value_22 == "Event.prototype.target:get"
                if value_23:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l8518_de75b18ee6_0.get()
                value_25 = value_24 == "Event.prototype.currentTarget:get"
                if value_25:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l8518_de75b18ee6_0.get()
                value_27 = value_26 == "Event.prototype.srcElement:get"
                if value_27:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l8518_de75b18ee6_0.get()
                value_29 = value_28 == "Event.prototype.type:get"
                if value_29:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_30 = local_t2p_l8518_de75b18ee6_0.get()
                value_31 = value_30 == "Event.prototype.cancelable:get"
                if value_31:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l8518_de75b18ee6_0.get()
                value_33 = value_32 == "Event.prototype.defaultPrevented:get"
                if value_33:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l8518_de75b18ee6_0.get()
                value_35 = value_34 == "Event.prototype.timeStamp:get"
                if value_35:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_36 = local_t2p_l8518_de75b18ee6_0.get()
                value_37 = value_36 == "Event.prototype.composedPath"
                if value_37:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l8518_de75b18ee6_0.get()
                value_39 = value_38 == "Event.prototype.returnValue:get"
                if value_39:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l8518_de75b18ee6_0.get()
                value_41 = value_40 == "Event.prototype.returnValue:set"
                if value_41:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = local_t2p_l8518_de75b18ee6_0.get()
                value_43 = value_42 == "Event.prototype.bubbles:get"
                if value_43:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l8518_de75b18ee6_0.get()
                value_45 = value_44 == "Event.prototype.composed:get"
                if value_45:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_46 = local_t2p_l8518_de75b18ee6_0.get()
                value_47 = value_46 == "Event.prototype.eventPhase:get"
                if value_47:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_48 = local_t2p_l8518_de75b18ee6_0.get()
                value_49 = value_48 == "Event.prototype.cancelBubble:get"
                if value_49:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_50 = local_t2p_l8518_de75b18ee6_0.get()
                value_51 = value_50 == "Event.prototype.cancelBubble:set"
                if value_51:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_52 = local_t2p_l8518_de75b18ee6_0.get()
                value_53 = value_52 == "Event.prototype.stopPropagation"
                if value_53:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_54 = local_t2p_l8518_de75b18ee6_0.get()
                value_55 = value_54 == "Event.prototype.isTrusted:get"
                if value_55:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_56 = local_t2p_l8518_de75b18ee6_0.get()
                value_57 = value_56 == "Event.prototype.nodejs.util.inspect.custom"
                if value_57:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_58 = local_t2p_l8518_de75b18ee6_0.get()
                value_59 = value_58 == "CustomEvent"
                if value_59:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_60 = local_t2p_l8518_de75b18ee6_0.get()
                value_61 = value_60 == "CustomEvent.prototype.constructor"
                if value_61:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = local_t2p_l8518_de75b18ee6_0.get()
                value_63 = value_62 == "CustomEvent.prototype.detail:get"
                if value_63:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_64 = local_t2p_l8518_de75b18ee6_0.get()
                value_65 = value_64 == "MessageEvent"
                if value_65:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = local_t2p_l8518_de75b18ee6_0.get()
                value_67 = value_66 == "MessageEvent.prototype.constructor"
                if value_67:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_68 = local_t2p_l8518_de75b18ee6_0.get()
                value_69 = value_68 == "MessageEvent.prototype.data:get"
                if value_69:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_70 = local_t2p_l8518_de75b18ee6_0.get()
                value_71 = value_70 == "MessageEvent.prototype.origin:get"
                if value_71:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_72 = local_t2p_l8518_de75b18ee6_0.get()
                value_73 = value_72 == "MessageEvent.prototype.lastEventId:get"
                if value_73:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_74 = local_t2p_l8518_de75b18ee6_0.get()
                value_75 = value_74 == "MessageEvent.prototype.source:get"
                if value_75:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_76 = local_t2p_l8518_de75b18ee6_0.get()
                value_77 = value_76 == "MessageEvent.prototype.ports:get"
                if value_77:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_78 = local_t2p_l8518_de75b18ee6_0.get()
                value_79 = value_78 == "MessageEvent.prototype.initMessageEvent"
                if value_79:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_80 = local_t2p_l8518_de75b18ee6_0.get()
                value_81 = value_80 == "EventTarget"
                if value_81:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_82 = local_t2p_l8518_de75b18ee6_0.get()
                value_83 = value_82 == "EventTarget.prototype.constructor"
                if value_83:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_84 = local_t2p_l8518_de75b18ee6_0.get()
                value_85 = value_84 == "EventTarget.prototype.addEventListener"
                if value_85:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_86 = local_t2p_l8518_de75b18ee6_0.get()
                value_87 = value_86 == "EventTarget.prototype.removeEventListener"
                if value_87:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_88 = local_t2p_l8518_de75b18ee6_0.get()
                value_89 = value_88 == "EventTarget.prototype.dispatchEvent"
                if value_89:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_90 = local_t2p_l8518_de75b18ee6_0.get()
                value_91 = value_90 == "EventTarget.prototype.kNewListener"
                if value_91:
                    try:
                        return 7.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_92 = local_t2p_l8518_de75b18ee6_0.get()
                value_93 = value_92 == "EventTarget.prototype.kRemoveListener"
                if value_93:
                    try:
                        return 4.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_94 = local_t2p_l8518_de75b18ee6_0.get()
                value_95 = value_94 == "EventTarget.prototype.kRemoveWeakListenerHelper"
                if value_95:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_96 = local_t2p_l8518_de75b18ee6_0.get()
                value_97 = value_96 == "EventTarget.prototype.nodejs.internal.kHybridDispatch"
                if value_97:
                    try:
                        return 3.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_98 = local_t2p_l8518_de75b18ee6_0.get()
                value_99 = value_98 == "EventTarget.prototype.kCreateEvent"
                if value_99:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_100 = local_t2p_l8518_de75b18ee6_0.get()
                value_101 = value_100 == "EventTarget.prototype.nodejs.util.inspect.custom"
                if value_101:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_102 = local_t2p_l8518_de75b18ee6_0.get()
                value_103 = value_102 == "NodeEventTarget"
                if value_103:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_104 = local_t2p_l8518_de75b18ee6_0.get()
                value_105 = value_104 == "NodeEventTarget.prototype.constructor"
                if value_105:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_106 = local_t2p_l8518_de75b18ee6_0.get()
                value_107 = value_106 == "NodeEventTarget.prototype.setMaxListeners"
                if value_107:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_108 = local_t2p_l8518_de75b18ee6_0.get()
                value_109 = value_108 == "NodeEventTarget.prototype.getMaxListeners"
                if value_109:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_110 = local_t2p_l8518_de75b18ee6_0.get()
                value_111 = value_110 == "NodeEventTarget.prototype.eventNames"
                if value_111:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_112 = local_t2p_l8518_de75b18ee6_0.get()
                value_113 = value_112 == "NodeEventTarget.prototype.listenerCount"
                if value_113:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_114 = local_t2p_l8518_de75b18ee6_0.get()
                value_115 = value_114 == "NodeEventTarget.prototype.off"
                if value_115:
                    try:
                        return 3.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_116 = local_t2p_l8518_de75b18ee6_0.get()
                value_117 = value_116 == "NodeEventTarget.prototype.removeListener"
                if value_117:
                    try:
                        return 3.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_118 = local_t2p_l8518_de75b18ee6_0.get()
                value_119 = value_118 == "NodeEventTarget.prototype.on"
                if value_119:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_120 = local_t2p_l8518_de75b18ee6_0.get()
                value_121 = value_120 == "NodeEventTarget.prototype.addListener"
                if value_121:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_122 = local_t2p_l8518_de75b18ee6_0.get()
                value_123 = value_122 == "NodeEventTarget.prototype.emit"
                if value_123:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_124 = local_t2p_l8518_de75b18ee6_0.get()
                value_125 = value_124 == "NodeEventTarget.prototype.once"
                if value_125:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_126 = local_t2p_l8518_de75b18ee6_0.get()
                value_127 = value_126 == "NodeEventTarget.prototype.removeAllListeners"
                if value_127:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_128 = local_t2p_l8518_de75b18ee6_0.get()
                value_129 = value_128 == "DOMException"
                if value_129:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_130 = local_t2p_l8518_de75b18ee6_0.get()
                value_131 = value_130 == "DOMException.prototype.constructor"
                if value_131:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_132 = local_t2p_l8518_de75b18ee6_0.get()
                value_133 = value_132 == "DOMException.prototype.name:get"
                if value_133:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_134 = local_t2p_l8518_de75b18ee6_0.get()
                value_135 = value_134 == "DOMException.prototype.message:get"
                if value_135:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_136 = local_t2p_l8518_de75b18ee6_0.get()
                value_137 = value_136 == "DOMException.prototype.code:get"
                if value_137:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_138 = local_t2p_l8518_de75b18ee6_0.get()
                value_139 = value_138 == "DOMException.prototype.messaging_clone_symbol"
                if value_139:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_140 = local_t2p_l8518_de75b18ee6_0.get()
                value_141 = value_140 == "DOMException.prototype.messaging_deserialize_symbol"
                if value_141:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_142 = local_t2p_l8518_de75b18ee6_0.get()
                value_143 = value_142 == "DOMException.instance.stack:get"
                if value_143:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_144 = local_t2p_l8518_de75b18ee6_0.get()
                value_145 = value_144 == "DOMException.instance.stack:set"
                if value_145:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_146 = local_t2p_l8518_de75b18ee6_0.get()
                value_147 = value_146 == "MessageChannel"
                if value_147:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_148 = local_t2p_l8518_de75b18ee6_0.get()
                value_149 = value_148 == "MessageChannel.prototype.constructor"
                if value_149:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_150 = local_t2p_l8518_de75b18ee6_0.get()
                value_151 = value_150 == "MessagePort"
                if value_151:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_152 = local_t2p_l8518_de75b18ee6_0.get()
                value_153 = value_152 == "MessagePort.prototype.postMessage"
                if value_153:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_154 = local_t2p_l8518_de75b18ee6_0.get()
                value_155 = value_154 == "MessagePort.prototype.start"
                if value_155:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_156 = local_t2p_l8518_de75b18ee6_0.get()
                value_157 = value_156 == "MessagePort.prototype.constructor"
                if value_157:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_158 = local_t2p_l8518_de75b18ee6_0.get()
                value_159 = value_158 == "MessagePort.prototype.ref"
                if value_159:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_160 = local_t2p_l8518_de75b18ee6_0.get()
                value_161 = value_160 == "MessagePort.prototype.unref"
                if value_161:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_162 = local_t2p_l8518_de75b18ee6_0.get()
                value_163 = value_162 == "MessagePort.prototype.hasRef"
                if value_163:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_164 = local_t2p_l8518_de75b18ee6_0.get()
                value_165 = value_164 == "MessagePort.prototype.onmessage:get"
                if value_165:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_166 = local_t2p_l8518_de75b18ee6_0.get()
                value_167 = value_166 == "MessagePort.prototype.onmessage:set"
                if value_167:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_168 = local_t2p_l8518_de75b18ee6_0.get()
                value_169 = value_168 == "MessagePort.prototype.onmessageerror:get"
                if value_169:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_170 = local_t2p_l8518_de75b18ee6_0.get()
                value_171 = value_170 == "MessagePort.prototype.onmessageerror:set"
                if value_171:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_172 = local_t2p_l8518_de75b18ee6_0.get()
                value_173 = value_172 == "MessagePort.prototype.close"
                if value_173:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_174 = local_t2p_l8518_de75b18ee6_0.get()
                value_175 = value_174 == "MessagePort.prototype.kCreateEvent"
                if value_175:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_176 = local_t2p_l8518_de75b18ee6_0.get()
                value_177 = value_176 == "MessagePort.prototype.oninit"
                if value_177:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_178 = local_t2p_l8518_de75b18ee6_0.get()
                value_179 = value_178 == "MessagePort.prototype.handle_onclose"
                if value_179:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_180 = local_t2p_l8518_de75b18ee6_0.get()
                value_181 = value_180 == "MessagePort.prototype.nodejs.util.inspect.custom"
                if value_181:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_182 = local_t2p_l8518_de75b18ee6_0.get()
                value_183 = value_182 == "MessagePort.instance.kNewListener"
                if value_183:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_184 = local_t2p_l8518_de75b18ee6_0.get()
                value_185 = value_184 == "MessagePort.instance.kRemoveListener"
                if value_185:
                    try:
                        return 2.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_186 = local_t2p_l8518_de75b18ee6_0.get()
                value_187 = value_186 == "MessagePortCloseEvent"
                if value_187:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_188 = local_t2p_l8518_de75b18ee6_0.get()
                value_189 = value_188 == "MessagePortCloseEvent.prototype.constructor"
                if value_189:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_190 = -(1.0)
                return value_190
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_metadata_ts_eventNativeFunc_c351b4b6ee(state, local_t2p_l8519_1755817b11_0) -> str:
    "Generated function: fn_t2p_rt_event_metadata_ts_eventNativeFunc_c351b4b6ee"
    with state._heap.frame(state, (local_t2p_l8519_1755817b11_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8519_1755817b11_0.get()
                value_3 = value_2 == "EventTarget.abortCallback"
                if value_3:
                    try:
                        return "() => {\n          this.removeEventListener(type, listener, options);\n        }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8519_1755817b11_0.get()
                value_5 = value_4 == "DOMException.invalidThis.toString"
                if value_5:
                    try:
                        return "value() {\n        return `${this.name} [${key}]: ${this.message}`;\n      }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l8519_1755817b11_0.get()
                value_7 = value_6 == "MessagePort.eventHandler"
                if value_7:
                    try:
                        return "function eventHandler(...args) {\n    if (typeof eventHandler.handler !== 'function') {\n      return;\n    }\n    return ReflectApply(eventHandler.handler, this, args);\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l8519_1755817b11_0.get()
                value_9 = value_8 == "MessagePort.compat.newListener"
                if value_9:
                    try:
                        return "function(name) {\n    if (name === eventName) newListener(eventEmitter.listenerCount(name));\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8519_1755817b11_0.get()
                value_11 = value_10 == "MessagePort.compat.removeListener"
                if value_11:
                    try:
                        return "function(name) {\n    if (name === eventName) removeListener(eventEmitter.listenerCount(name));\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8519_1755817b11_0.get()
                value_13 = value_12 == "Event"
                if value_13:
                    try:
                        return "class Event {\n  #cancelable = false;\n  #bubbles = false;\n  #composed = false;\n  #defaultPrevented = false;\n  #timestamp = now();\n  #propagationStopped = false;\n\n  /**\n   * @param {string} type\n   * @param {{\n   *   bubbles?: boolean,\n   *   cancelable?: boolean,\n   *   composed?: boolean,\n   * }} [options]\n   */\n  constructor(type, options = undefined) {\n    if (arguments.length === 0)\n      throw new ERR_MISSING_ARGS('type');\n    if (options != null)\n      validateObject(options, 'options');\n    this.#bubbles = !!options?.bubbles;\n    this.#cancelable = !!options?.cancelable;\n    this.#composed = !!options?.composed;\n\n    this[kType] = `${type}`;\n    if (options?.[kTrustEvent]) {\n      isTrustedSet.add(this);\n    }\n\n    this[kTarget] = null;\n    this[kIsBeingDispatched] = false;\n    this[kInPassiveListener] = false;\n  }\n\n  /**\n   * @param {string} type\n   * @param {boolean} [bubbles]\n   * @param {boolean} [cancelable]\n   */\n  initEvent(type, bubbles = false, cancelable = false) {\n    if (arguments.length === 0)\n      throw new ERR_MISSING_ARGS('type');\n\n    if (this[kIsBeingDispatched]) {\n      return;\n    }\n    this[kType] = `${type}`;\n    this.#bubbles = !!bubbles;\n    this.#cancelable = !!cancelable;\n  }\n\n  [customInspectSymbol](depth, options) {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    const name = this.constructor.name;\n    if (depth < 0)\n      return name;\n\n    const opts = ObjectAssign({}, options, {\n      depth: NumberIsInteger(options.depth) ? options.depth - 1 : options.depth,\n    });\n\n    return `${name} ${inspect({\n      type: this[kType],\n      defaultPrevented: this.#defaultPrevented,\n      cancelable: this.#cancelable,\n      timeStamp: this.#timestamp,\n    }, opts)}`;\n  }\n\n  stopImmediatePropagation() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    // Spec mention \"stopImmediatePropagation should set both \"stop propagation\"\n    // and \"stop immediate propagation\" flags\"\n    // cf: from https://dom.spec.whatwg.org/#dom-event-stopimmediatepropagation\n    this.stopPropagation();\n    this[kStop] = true;\n  }\n\n  preventDefault() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    if (!this.#cancelable || this[kInPassiveListener]) return;\n    this.#defaultPrevented = true;\n  }\n\n  /**\n   * @type {EventTarget}\n   */\n  get target() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kTarget];\n  }\n\n  /**\n   * @type {EventTarget}\n   */\n  get currentTarget() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kIsBeingDispatched] ? this[kTarget] : null;\n  }\n\n  /**\n   * @type {EventTarget}\n   */\n  get srcElement() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kTarget];\n  }\n\n  /**\n   * @type {string}\n   */\n  get type() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kType];\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get cancelable() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#cancelable;\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get defaultPrevented() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#cancelable && this.#defaultPrevented;\n  }\n\n  /**\n   * @type {number}\n   */\n  get timeStamp() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#timestamp;\n  }\n\n\n  // The following are non-op and unused properties/methods from Web API Event.\n  // These are not supported in Node.js and are provided purely for\n  // API completeness.\n  /**\n   * @returns {EventTarget[]}\n   */\n  composedPath() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kIsBeingDispatched] ? [this[kTarget]] : [];\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get returnValue() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return !this.#cancelable || !this.#defaultPrevented;\n  }\n\n  /**\n   * @type {boolean}\n   */\n  set returnValue(value) {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n\n    if (!value) {\n      if (!this.#cancelable || this[kInPassiveListener]) return;\n      this.#defaultPrevented = true;\n    }\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get bubbles() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#bubbles;\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get composed() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#composed;\n  }\n\n  /**\n   * @type {number}\n   */\n  get eventPhase() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kIsBeingDispatched] ? Event.AT_TARGET : Event.NONE;\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get cancelBubble() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#propagationStopped;\n  }\n\n  /**\n   * @type {boolean}\n   */\n  set cancelBubble(value) {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    if (value) {\n      this.#propagationStopped = true;\n    }\n  }\n\n  stopPropagation() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    this.#propagationStopped = true;\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8519_1755817b11_0.get()
                value_15 = value_14 == "Event.prototype.constructor"
                if value_15:
                    try:
                        return "class Event {\n  #cancelable = false;\n  #bubbles = false;\n  #composed = false;\n  #defaultPrevented = false;\n  #timestamp = now();\n  #propagationStopped = false;\n\n  /**\n   * @param {string} type\n   * @param {{\n   *   bubbles?: boolean,\n   *   cancelable?: boolean,\n   *   composed?: boolean,\n   * }} [options]\n   */\n  constructor(type, options = undefined) {\n    if (arguments.length === 0)\n      throw new ERR_MISSING_ARGS('type');\n    if (options != null)\n      validateObject(options, 'options');\n    this.#bubbles = !!options?.bubbles;\n    this.#cancelable = !!options?.cancelable;\n    this.#composed = !!options?.composed;\n\n    this[kType] = `${type}`;\n    if (options?.[kTrustEvent]) {\n      isTrustedSet.add(this);\n    }\n\n    this[kTarget] = null;\n    this[kIsBeingDispatched] = false;\n    this[kInPassiveListener] = false;\n  }\n\n  /**\n   * @param {string} type\n   * @param {boolean} [bubbles]\n   * @param {boolean} [cancelable]\n   */\n  initEvent(type, bubbles = false, cancelable = false) {\n    if (arguments.length === 0)\n      throw new ERR_MISSING_ARGS('type');\n\n    if (this[kIsBeingDispatched]) {\n      return;\n    }\n    this[kType] = `${type}`;\n    this.#bubbles = !!bubbles;\n    this.#cancelable = !!cancelable;\n  }\n\n  [customInspectSymbol](depth, options) {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    const name = this.constructor.name;\n    if (depth < 0)\n      return name;\n\n    const opts = ObjectAssign({}, options, {\n      depth: NumberIsInteger(options.depth) ? options.depth - 1 : options.depth,\n    });\n\n    return `${name} ${inspect({\n      type: this[kType],\n      defaultPrevented: this.#defaultPrevented,\n      cancelable: this.#cancelable,\n      timeStamp: this.#timestamp,\n    }, opts)}`;\n  }\n\n  stopImmediatePropagation() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    // Spec mention \"stopImmediatePropagation should set both \"stop propagation\"\n    // and \"stop immediate propagation\" flags\"\n    // cf: from https://dom.spec.whatwg.org/#dom-event-stopimmediatepropagation\n    this.stopPropagation();\n    this[kStop] = true;\n  }\n\n  preventDefault() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    if (!this.#cancelable || this[kInPassiveListener]) return;\n    this.#defaultPrevented = true;\n  }\n\n  /**\n   * @type {EventTarget}\n   */\n  get target() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kTarget];\n  }\n\n  /**\n   * @type {EventTarget}\n   */\n  get currentTarget() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kIsBeingDispatched] ? this[kTarget] : null;\n  }\n\n  /**\n   * @type {EventTarget}\n   */\n  get srcElement() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kTarget];\n  }\n\n  /**\n   * @type {string}\n   */\n  get type() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kType];\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get cancelable() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#cancelable;\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get defaultPrevented() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#cancelable && this.#defaultPrevented;\n  }\n\n  /**\n   * @type {number}\n   */\n  get timeStamp() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#timestamp;\n  }\n\n\n  // The following are non-op and unused properties/methods from Web API Event.\n  // These are not supported in Node.js and are provided purely for\n  // API completeness.\n  /**\n   * @returns {EventTarget[]}\n   */\n  composedPath() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kIsBeingDispatched] ? [this[kTarget]] : [];\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get returnValue() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return !this.#cancelable || !this.#defaultPrevented;\n  }\n\n  /**\n   * @type {boolean}\n   */\n  set returnValue(value) {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n\n    if (!value) {\n      if (!this.#cancelable || this[kInPassiveListener]) return;\n      this.#defaultPrevented = true;\n    }\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get bubbles() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#bubbles;\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get composed() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#composed;\n  }\n\n  /**\n   * @type {number}\n   */\n  get eventPhase() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kIsBeingDispatched] ? Event.AT_TARGET : Event.NONE;\n  }\n\n  /**\n   * @type {boolean}\n   */\n  get cancelBubble() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#propagationStopped;\n  }\n\n  /**\n   * @type {boolean}\n   */\n  set cancelBubble(value) {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    if (value) {\n      this.#propagationStopped = true;\n    }\n  }\n\n  stopPropagation() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    this.#propagationStopped = true;\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8519_1755817b11_0.get()
                value_17 = value_16 == "Event.prototype.initEvent"
                if value_17:
                    try:
                        return "initEvent(type, bubbles = false, cancelable = false) {\n    if (arguments.length === 0)\n      throw new ERR_MISSING_ARGS('type');\n\n    if (this[kIsBeingDispatched]) {\n      return;\n    }\n    this[kType] = `${type}`;\n    this.#bubbles = !!bubbles;\n    this.#cancelable = !!cancelable;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l8519_1755817b11_0.get()
                value_19 = value_18 == "Event.prototype.stopImmediatePropagation"
                if value_19:
                    try:
                        return "stopImmediatePropagation() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    // Spec mention \"stopImmediatePropagation should set both \"stop propagation\"\n    // and \"stop immediate propagation\" flags\"\n    // cf: from https://dom.spec.whatwg.org/#dom-event-stopimmediatepropagation\n    this.stopPropagation();\n    this[kStop] = true;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l8519_1755817b11_0.get()
                value_21 = value_20 == "Event.prototype.preventDefault"
                if value_21:
                    try:
                        return "preventDefault() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    if (!this.#cancelable || this[kInPassiveListener]) return;\n    this.#defaultPrevented = true;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l8519_1755817b11_0.get()
                value_23 = value_22 == "Event.prototype.target:get"
                if value_23:
                    try:
                        return "get target() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kTarget];\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l8519_1755817b11_0.get()
                value_25 = value_24 == "Event.prototype.currentTarget:get"
                if value_25:
                    try:
                        return "get currentTarget() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kIsBeingDispatched] ? this[kTarget] : null;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l8519_1755817b11_0.get()
                value_27 = value_26 == "Event.prototype.srcElement:get"
                if value_27:
                    try:
                        return "get srcElement() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kTarget];\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l8519_1755817b11_0.get()
                value_29 = value_28 == "Event.prototype.type:get"
                if value_29:
                    try:
                        return "get type() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kType];\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_30 = local_t2p_l8519_1755817b11_0.get()
                value_31 = value_30 == "Event.prototype.cancelable:get"
                if value_31:
                    try:
                        return "get cancelable() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#cancelable;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l8519_1755817b11_0.get()
                value_33 = value_32 == "Event.prototype.defaultPrevented:get"
                if value_33:
                    try:
                        return "get defaultPrevented() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#cancelable && this.#defaultPrevented;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l8519_1755817b11_0.get()
                value_35 = value_34 == "Event.prototype.timeStamp:get"
                if value_35:
                    try:
                        return "get timeStamp() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#timestamp;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_36 = local_t2p_l8519_1755817b11_0.get()
                value_37 = value_36 == "Event.prototype.composedPath"
                if value_37:
                    try:
                        return "composedPath() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kIsBeingDispatched] ? [this[kTarget]] : [];\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l8519_1755817b11_0.get()
                value_39 = value_38 == "Event.prototype.returnValue:get"
                if value_39:
                    try:
                        return "get returnValue() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return !this.#cancelable || !this.#defaultPrevented;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l8519_1755817b11_0.get()
                value_41 = value_40 == "Event.prototype.returnValue:set"
                if value_41:
                    try:
                        return "set returnValue(value) {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n\n    if (!value) {\n      if (!this.#cancelable || this[kInPassiveListener]) return;\n      this.#defaultPrevented = true;\n    }\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = local_t2p_l8519_1755817b11_0.get()
                value_43 = value_42 == "Event.prototype.bubbles:get"
                if value_43:
                    try:
                        return "get bubbles() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#bubbles;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l8519_1755817b11_0.get()
                value_45 = value_44 == "Event.prototype.composed:get"
                if value_45:
                    try:
                        return "get composed() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#composed;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_46 = local_t2p_l8519_1755817b11_0.get()
                value_47 = value_46 == "Event.prototype.eventPhase:get"
                if value_47:
                    try:
                        return "get eventPhase() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this[kIsBeingDispatched] ? Event.AT_TARGET : Event.NONE;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_48 = local_t2p_l8519_1755817b11_0.get()
                value_49 = value_48 == "Event.prototype.cancelBubble:get"
                if value_49:
                    try:
                        return "get cancelBubble() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    return this.#propagationStopped;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_50 = local_t2p_l8519_1755817b11_0.get()
                value_51 = value_50 == "Event.prototype.cancelBubble:set"
                if value_51:
                    try:
                        return "set cancelBubble(value) {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    if (value) {\n      this.#propagationStopped = true;\n    }\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_52 = local_t2p_l8519_1755817b11_0.get()
                value_53 = value_52 == "Event.prototype.stopPropagation"
                if value_53:
                    try:
                        return "stopPropagation() {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    this.#propagationStopped = true;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_54 = local_t2p_l8519_1755817b11_0.get()
                value_55 = value_54 == "Event.prototype.isTrusted:get"
                if value_55:
                    try:
                        return "get isTrusted() {\n    return isTrustedSet.has(this);\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_56 = local_t2p_l8519_1755817b11_0.get()
                value_57 = value_56 == "Event.prototype.nodejs.util.inspect.custom"
                if value_57:
                    try:
                        return "[customInspectSymbol](depth, options) {\n    if (!isEvent(this))\n      throw new ERR_INVALID_THIS('Event');\n    const name = this.constructor.name;\n    if (depth < 0)\n      return name;\n\n    const opts = ObjectAssign({}, options, {\n      depth: NumberIsInteger(options.depth) ? options.depth - 1 : options.depth,\n    });\n\n    return `${name} ${inspect({\n      type: this[kType],\n      defaultPrevented: this.#defaultPrevented,\n      cancelable: this.#cancelable,\n      timeStamp: this.#timestamp,\n    }, opts)}`;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_58 = local_t2p_l8519_1755817b11_0.get()
                value_59 = value_58 == "CustomEvent"
                if value_59:
                    try:
                        return "class CustomEvent extends Event {\n  /**\n   * @constructor\n   * @param {string} type\n   * @param {{\n   *   bubbles?: boolean,\n   *   cancelable?: boolean,\n   *   composed?: boolean,\n   *   detail?: any,\n   * }} [options]\n   */\n  constructor(type, options = kEmptyObject) {\n    if (arguments.length === 0)\n      throw new ERR_MISSING_ARGS('type');\n    super(type, options);\n    this[kDetail] = options?.detail ?? null;\n  }\n\n  /**\n   * @type {any}\n   */\n  get detail() {\n    if (!isCustomEvent(this))\n      throw new ERR_INVALID_THIS('CustomEvent');\n    return this[kDetail];\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_60 = local_t2p_l8519_1755817b11_0.get()
                value_61 = value_60 == "CustomEvent.prototype.constructor"
                if value_61:
                    try:
                        return "class CustomEvent extends Event {\n  /**\n   * @constructor\n   * @param {string} type\n   * @param {{\n   *   bubbles?: boolean,\n   *   cancelable?: boolean,\n   *   composed?: boolean,\n   *   detail?: any,\n   * }} [options]\n   */\n  constructor(type, options = kEmptyObject) {\n    if (arguments.length === 0)\n      throw new ERR_MISSING_ARGS('type');\n    super(type, options);\n    this[kDetail] = options?.detail ?? null;\n  }\n\n  /**\n   * @type {any}\n   */\n  get detail() {\n    if (!isCustomEvent(this))\n      throw new ERR_INVALID_THIS('CustomEvent');\n    return this[kDetail];\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = local_t2p_l8519_1755817b11_0.get()
                value_63 = value_62 == "CustomEvent.prototype.detail:get"
                if value_63:
                    try:
                        return "get detail() {\n    if (!isCustomEvent(this))\n      throw new ERR_INVALID_THIS('CustomEvent');\n    return this[kDetail];\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_64 = local_t2p_l8519_1755817b11_0.get()
                value_65 = value_64 == "MessageEvent"
                if value_65:
                    try:
                        return "class _MessageEvent extends Event {\n      static {\n        __name(this, \"MessageEvent\");\n      }\n      #eventInit;\n      constructor(type, eventInitDict = {}) {\n        if (type === kConstruct) {\n          super(arguments[1], arguments[2]);\n          webidl.util.markAsUncloneable(this);\n          return;\n        }\n        const prefix = \"MessageEvent constructor\";\n        webidl.argumentLengthCheck(arguments, 1, prefix);\n        type = webidl.converters.DOMString(type, prefix, \"type\");\n        eventInitDict = webidl.converters.MessageEventInit(eventInitDict, prefix, \"eventInitDict\");\n        super(type, eventInitDict);\n        this.#eventInit = eventInitDict;\n        webidl.util.markAsUncloneable(this);\n      }\n      get data() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.data;\n      }\n      get origin() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.origin;\n      }\n      get lastEventId() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.lastEventId;\n      }\n      get source() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.source;\n      }\n      get ports() {\n        webidl.brandCheck(this, _MessageEvent);\n        if (!Object.isFrozen(this.#eventInit.ports)) {\n          Object.freeze(this.#eventInit.ports);\n        }\n        return this.#eventInit.ports;\n      }\n      initMessageEvent(type, bubbles = false, cancelable = false, data = null, origin = \"\", lastEventId = \"\", source = null, ports = []) {\n        webidl.brandCheck(this, _MessageEvent);\n        webidl.argumentLengthCheck(arguments, 1, \"MessageEvent.initMessageEvent\");\n        return new _MessageEvent(type, {\n          bubbles,\n          cancelable,\n          data,\n          origin,\n          lastEventId,\n          source,\n          ports\n        });\n      }\n      static createFastMessageEvent(type, init) {\n        const messageEvent = new _MessageEvent(kConstruct, type, init);\n        messageEvent.#eventInit = init;\n        messageEvent.#eventInit.data ??= null;\n        messageEvent.#eventInit.origin ??= \"\";\n        messageEvent.#eventInit.lastEventId ??= \"\";\n        messageEvent.#eventInit.source ??= null;\n        messageEvent.#eventInit.ports ??= [];\n        return messageEvent;\n      }\n    }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_66 = local_t2p_l8519_1755817b11_0.get()
                value_67 = value_66 == "MessageEvent.prototype.constructor"
                if value_67:
                    try:
                        return "class _MessageEvent extends Event {\n      static {\n        __name(this, \"MessageEvent\");\n      }\n      #eventInit;\n      constructor(type, eventInitDict = {}) {\n        if (type === kConstruct) {\n          super(arguments[1], arguments[2]);\n          webidl.util.markAsUncloneable(this);\n          return;\n        }\n        const prefix = \"MessageEvent constructor\";\n        webidl.argumentLengthCheck(arguments, 1, prefix);\n        type = webidl.converters.DOMString(type, prefix, \"type\");\n        eventInitDict = webidl.converters.MessageEventInit(eventInitDict, prefix, \"eventInitDict\");\n        super(type, eventInitDict);\n        this.#eventInit = eventInitDict;\n        webidl.util.markAsUncloneable(this);\n      }\n      get data() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.data;\n      }\n      get origin() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.origin;\n      }\n      get lastEventId() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.lastEventId;\n      }\n      get source() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.source;\n      }\n      get ports() {\n        webidl.brandCheck(this, _MessageEvent);\n        if (!Object.isFrozen(this.#eventInit.ports)) {\n          Object.freeze(this.#eventInit.ports);\n        }\n        return this.#eventInit.ports;\n      }\n      initMessageEvent(type, bubbles = false, cancelable = false, data = null, origin = \"\", lastEventId = \"\", source = null, ports = []) {\n        webidl.brandCheck(this, _MessageEvent);\n        webidl.argumentLengthCheck(arguments, 1, \"MessageEvent.initMessageEvent\");\n        return new _MessageEvent(type, {\n          bubbles,\n          cancelable,\n          data,\n          origin,\n          lastEventId,\n          source,\n          ports\n        });\n      }\n      static createFastMessageEvent(type, init) {\n        const messageEvent = new _MessageEvent(kConstruct, type, init);\n        messageEvent.#eventInit = init;\n        messageEvent.#eventInit.data ??= null;\n        messageEvent.#eventInit.origin ??= \"\";\n        messageEvent.#eventInit.lastEventId ??= \"\";\n        messageEvent.#eventInit.source ??= null;\n        messageEvent.#eventInit.ports ??= [];\n        return messageEvent;\n      }\n    }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_68 = local_t2p_l8519_1755817b11_0.get()
                value_69 = value_68 == "MessageEvent.prototype.data:get"
                if value_69:
                    try:
                        return "get data() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.data;\n      }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_70 = local_t2p_l8519_1755817b11_0.get()
                value_71 = value_70 == "MessageEvent.prototype.origin:get"
                if value_71:
                    try:
                        return "get origin() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.origin;\n      }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_72 = local_t2p_l8519_1755817b11_0.get()
                value_73 = value_72 == "MessageEvent.prototype.lastEventId:get"
                if value_73:
                    try:
                        return "get lastEventId() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.lastEventId;\n      }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_74 = local_t2p_l8519_1755817b11_0.get()
                value_75 = value_74 == "MessageEvent.prototype.source:get"
                if value_75:
                    try:
                        return "get source() {\n        webidl.brandCheck(this, _MessageEvent);\n        return this.#eventInit.source;\n      }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_76 = local_t2p_l8519_1755817b11_0.get()
                value_77 = value_76 == "MessageEvent.prototype.ports:get"
                if value_77:
                    try:
                        return "get ports() {\n        webidl.brandCheck(this, _MessageEvent);\n        if (!Object.isFrozen(this.#eventInit.ports)) {\n          Object.freeze(this.#eventInit.ports);\n        }\n        return this.#eventInit.ports;\n      }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_78 = local_t2p_l8519_1755817b11_0.get()
                value_79 = value_78 == "MessageEvent.prototype.initMessageEvent"
                if value_79:
                    try:
                        return "initMessageEvent(type, bubbles = false, cancelable = false, data = null, origin = \"\", lastEventId = \"\", source = null, ports = []) {\n        webidl.brandCheck(this, _MessageEvent);\n        webidl.argumentLengthCheck(arguments, 1, \"MessageEvent.initMessageEvent\");\n        return new _MessageEvent(type, {\n          bubbles,\n          cancelable,\n          data,\n          origin,\n          lastEventId,\n          source,\n          ports\n        });\n      }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_80 = local_t2p_l8519_1755817b11_0.get()
                value_81 = value_80 == "EventTarget"
                if value_81:
                    try:
                        return "class EventTarget {\n  // Used in checking whether an object is an EventTarget. This is a well-known\n  // symbol as EventTarget may be used cross-realm.\n  // Ref: https://github.com/nodejs/node/pull/33661\n  static [kIsEventTarget] = true;\n\n  constructor() {\n    initEventTarget(this);\n  }\n\n  [kNewListener](size, type, listener, once, capture, passive, weak) {\n    if (this[kMaxEventTargetListeners] > 0 &&\n        size > this[kMaxEventTargetListeners] &&\n        !this[kMaxEventTargetListenersWarned]) {\n      this[kMaxEventTargetListenersWarned] = true;\n      // No error code for this since it is a Warning\n      // eslint-disable-next-line no-restricted-syntax\n      const w = new Error('Possible EventTarget memory leak detected. ' +\n                          `${size} ${type} listeners ` +\n                          `added to ${inspect(this, { depth: -1 })}. MaxListeners is ${this[kMaxEventTargetListeners]}. Use ` +\n                          'events.setMaxListeners() to increase limit');\n      w.name = 'MaxListenersExceededWarning';\n      w.target = this;\n      w.type = type;\n      w.count = size;\n      process.emitWarning(w);\n    }\n  }\n  [kRemoveListener](size, type, listener, capture) {}\n\n  /**\n   * @callback EventTargetCallback\n   * @param {Event} event\n   */\n\n  /**\n   * @typedef {{ handleEvent: EventTargetCallback }} EventListener\n   */\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @param {{\n   *   capture?: boolean,\n   *   once?: boolean,\n   *   passive?: boolean,\n   *   signal?: AbortSignal\n   * }} [options]\n   */\n  addEventListener(type, listener, options = kEmptyObject) {\n    if (!isEventTarget(this))\n      throw new ERR_INVALID_THIS('EventTarget');\n    if (arguments.length < 2)\n      throw new ERR_MISSING_ARGS('type', 'listener');\n\n    let once = false;\n    let capture = false;\n    let passive = false;\n    let isNodeStyleListener = false;\n    let weak = false;\n    let resistStopPropagation = false;\n\n    if (options !== kEmptyObject) {\n      // We validateOptions before the validateListener check because the spec\n      // requires us to hit getters.\n      options = validateEventListenerOptions(options);\n\n      once = options.once;\n      capture = options.capture;\n      passive = options.passive;\n      isNodeStyleListener = options.isNodeStyleListener;\n      weak = options.weak;\n      resistStopPropagation = options.resistStopPropagation;\n\n      const signal = options.signal;\n\n      validateAbortSignal(signal, 'options.signal');\n\n      if (signal) {\n        if (signal.aborted) {\n          return;\n        }\n        signal.addEventListener('abort', () => {\n          this.removeEventListener(type, listener, options);\n        }, { __proto__: null, once: true, [kWeakHandler]: this, [kResistStopPropagation]: true });\n      }\n    }\n\n    if (!validateEventListener(listener)) {\n      // The DOM silently allows passing undefined as a second argument\n      // No error code for this since it is a Warning\n      // eslint-disable-next-line no-restricted-syntax\n      const w = new Error(`addEventListener called with ${listener}` +\n                          ' which has no effect.');\n      w.name = 'AddEventListenerArgumentTypeWarning';\n      w.target = this;\n      w.type = type;\n      process.emitWarning(w);\n      return;\n    }\n\n    type = webidl.converters.DOMString(type);\n\n    let root = this[kEvents].get(type);\n\n    if (root === undefined) {\n      root = { size: 1, next: undefined, resistStopPropagation: Boolean(resistStopPropagation) };\n      // This is the first handler in our linked list.\n      new Listener(this, type, root, listener, once, capture, passive,\n                   isNodeStyleListener, weak, resistStopPropagation);\n      this[kNewListener](\n        root.size,\n        type,\n        listener,\n        once,\n        capture,\n        passive,\n        weak);\n      this[kEvents].set(type, root);\n      return;\n    }\n\n    let handler = root.next;\n    let previous = root;\n\n    // We have to walk the linked list to see if we have a match\n    while (handler !== undefined && !handler.same(listener, capture)) {\n      previous = handler;\n      handler = handler.next;\n    }\n\n    if (handler !== undefined) { // Duplicate! Ignore\n      return;\n    }\n\n    new Listener(this, type, previous, listener, once, capture, passive,\n                 isNodeStyleListener, weak, resistStopPropagation);\n    root.size++;\n    root.resistStopPropagation ||= Boolean(resistStopPropagation);\n    this[kNewListener](root.size, type, listener, once, capture, passive, weak);\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @param {{\n   *   capture?: boolean,\n   * }} [options]\n   */\n  removeEventListener(type, listener, options = kEmptyObject) {\n    if (!isEventTarget(this))\n      throw new ERR_INVALID_THIS('EventTarget');\n    if (arguments.length < 2)\n      throw new ERR_MISSING_ARGS('type', 'listener');\n    if (!validateEventListener(listener))\n      return;\n\n    type = webidl.converters.DOMString(type);\n    const capture = options?.capture === true;\n\n    const root = this[kEvents].get(type);\n    if (root === undefined || root.next === undefined)\n      return;\n\n    let handler = root.next;\n    while (handler !== undefined) {\n      if (handler.same(listener, capture)) {\n        handler.remove();\n        root.size--;\n        if (root.size === 0)\n          this[kEvents].delete(type);\n        this[kRemoveListener](root.size, type, listener, capture);\n        break;\n      }\n      handler = handler.next;\n    }\n  }\n\n  [kRemoveWeakListenerHelper](type, listener) {\n    const root = this[kEvents].get(type);\n    if (root === undefined || root.next === undefined)\n      return;\n\n    const capture = listener.capture === true;\n\n    let handler = root.next;\n    while (handler !== undefined) {\n      if (handler === listener) {\n        handler.remove();\n        root.size--;\n        if (root.size === 0)\n          this[kEvents].delete(type);\n        // Undefined is passed as the listener as the listener was GCed\n        this[kRemoveListener](root.size, type, undefined, capture);\n        break;\n      }\n      handler = handler.next;\n    }\n  }\n\n  /**\n   * @param {Event} event\n   */\n  dispatchEvent(event) {\n    if (!isEventTarget(this))\n      throw new ERR_INVALID_THIS('EventTarget');\n    if (arguments.length < 1)\n      throw new ERR_MISSING_ARGS('event');\n\n    if (!(event instanceof Event))\n      throw new ERR_INVALID_ARG_TYPE('event', 'Event', event);\n\n    if (event[kIsBeingDispatched])\n      throw new ERR_EVENT_RECURSION(event.type);\n\n    this[kHybridDispatch](event, event.type, event);\n    return event.defaultPrevented !== true;\n  }\n\n  [kHybridDispatch](nodeValue, type, event) {\n    const createEvent = () => {\n      if (event === undefined) {\n        event = this[kCreateEvent](nodeValue, type);\n        event[kTarget] = this;\n        event[kIsBeingDispatched] = true;\n      }\n      return event;\n    };\n    if (event !== undefined) {\n      event[kTarget] = this;\n      event[kIsBeingDispatched] = true;\n    }\n\n    const root = this[kEvents].get(type);\n    if (root === undefined || root.next === undefined) {\n      if (event !== undefined)\n        event[kIsBeingDispatched] = false;\n      return true;\n    }\n\n    let handler = root.next;\n    let next;\n\n    const iterationCondition = () => {\n      if (handler === undefined) {\n        return false;\n      }\n      return root.resistStopPropagation || handler.passive || event?.[kStop] !== true;\n    };\n    while (iterationCondition()) {\n      // Cache the next item in case this iteration removes the current one\n      next = handler.next;\n\n      if (handler.removed || (event?.[kStop] === true && !handler.resistStopPropagation)) {\n        // Deal with the case an event is removed while event handlers are\n        // Being processed (removeEventListener called from a listener)\n        // And the case of event.stopImmediatePropagation() being called\n        // For events not flagged as resistStopPropagation\n        handler = next;\n        continue;\n      }\n      if (handler.once) {\n        handler.remove();\n        root.size--;\n        const { listener, capture } = handler;\n        this[kRemoveListener](root.size, type, listener, capture);\n      }\n\n      let arg;\n      try {\n        if (handler.isNodeStyleListener) {\n          arg = nodeValue;\n        } else {\n          arg = createEvent();\n        }\n        const callback = handler.weak ?\n          handler.callback.deref() : handler.callback;\n        let result;\n        if (callback) {\n          if (handler.passive && !handler.isNodeStyleListener) {\n            arg[kInPassiveListener] = true;\n          }\n          result = FunctionPrototypeCall(callback, this, arg);\n          if (!handler.isNodeStyleListener) {\n            arg[kIsBeingDispatched] = false;\n          }\n        }\n        if (result !== undefined && result !== null)\n          addCatch(result);\n      } catch (err) {\n        emitUncaughtException(err);\n      } finally {\n        if (arg?.[kInPassiveListener])\n          arg[kInPassiveListener] = false;\n      }\n\n      handler = next;\n    }\n\n    if (event !== undefined)\n      event[kIsBeingDispatched] = false;\n  }\n\n  [kCreateEvent](nodeValue, type) {\n    return new CustomEvent(type, { detail: nodeValue });\n  }\n  [customInspectSymbol](depth, options) {\n    const name = this.constructor.name;\n    if (depth < 0)\n      return name;\n\n    const opts = ObjectAssign({}, options, {\n      depth: NumberIsInteger(options.depth) ? options.depth - 1 : options.depth,\n    });\n\n    return `${name} ${inspect({}, opts)}`;\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_82 = local_t2p_l8519_1755817b11_0.get()
                value_83 = value_82 == "EventTarget.prototype.constructor"
                if value_83:
                    try:
                        return "class EventTarget {\n  // Used in checking whether an object is an EventTarget. This is a well-known\n  // symbol as EventTarget may be used cross-realm.\n  // Ref: https://github.com/nodejs/node/pull/33661\n  static [kIsEventTarget] = true;\n\n  constructor() {\n    initEventTarget(this);\n  }\n\n  [kNewListener](size, type, listener, once, capture, passive, weak) {\n    if (this[kMaxEventTargetListeners] > 0 &&\n        size > this[kMaxEventTargetListeners] &&\n        !this[kMaxEventTargetListenersWarned]) {\n      this[kMaxEventTargetListenersWarned] = true;\n      // No error code for this since it is a Warning\n      // eslint-disable-next-line no-restricted-syntax\n      const w = new Error('Possible EventTarget memory leak detected. ' +\n                          `${size} ${type} listeners ` +\n                          `added to ${inspect(this, { depth: -1 })}. MaxListeners is ${this[kMaxEventTargetListeners]}. Use ` +\n                          'events.setMaxListeners() to increase limit');\n      w.name = 'MaxListenersExceededWarning';\n      w.target = this;\n      w.type = type;\n      w.count = size;\n      process.emitWarning(w);\n    }\n  }\n  [kRemoveListener](size, type, listener, capture) {}\n\n  /**\n   * @callback EventTargetCallback\n   * @param {Event} event\n   */\n\n  /**\n   * @typedef {{ handleEvent: EventTargetCallback }} EventListener\n   */\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @param {{\n   *   capture?: boolean,\n   *   once?: boolean,\n   *   passive?: boolean,\n   *   signal?: AbortSignal\n   * }} [options]\n   */\n  addEventListener(type, listener, options = kEmptyObject) {\n    if (!isEventTarget(this))\n      throw new ERR_INVALID_THIS('EventTarget');\n    if (arguments.length < 2)\n      throw new ERR_MISSING_ARGS('type', 'listener');\n\n    let once = false;\n    let capture = false;\n    let passive = false;\n    let isNodeStyleListener = false;\n    let weak = false;\n    let resistStopPropagation = false;\n\n    if (options !== kEmptyObject) {\n      // We validateOptions before the validateListener check because the spec\n      // requires us to hit getters.\n      options = validateEventListenerOptions(options);\n\n      once = options.once;\n      capture = options.capture;\n      passive = options.passive;\n      isNodeStyleListener = options.isNodeStyleListener;\n      weak = options.weak;\n      resistStopPropagation = options.resistStopPropagation;\n\n      const signal = options.signal;\n\n      validateAbortSignal(signal, 'options.signal');\n\n      if (signal) {\n        if (signal.aborted) {\n          return;\n        }\n        signal.addEventListener('abort', () => {\n          this.removeEventListener(type, listener, options);\n        }, { __proto__: null, once: true, [kWeakHandler]: this, [kResistStopPropagation]: true });\n      }\n    }\n\n    if (!validateEventListener(listener)) {\n      // The DOM silently allows passing undefined as a second argument\n      // No error code for this since it is a Warning\n      // eslint-disable-next-line no-restricted-syntax\n      const w = new Error(`addEventListener called with ${listener}` +\n                          ' which has no effect.');\n      w.name = 'AddEventListenerArgumentTypeWarning';\n      w.target = this;\n      w.type = type;\n      process.emitWarning(w);\n      return;\n    }\n\n    type = webidl.converters.DOMString(type);\n\n    let root = this[kEvents].get(type);\n\n    if (root === undefined) {\n      root = { size: 1, next: undefined, resistStopPropagation: Boolean(resistStopPropagation) };\n      // This is the first handler in our linked list.\n      new Listener(this, type, root, listener, once, capture, passive,\n                   isNodeStyleListener, weak, resistStopPropagation);\n      this[kNewListener](\n        root.size,\n        type,\n        listener,\n        once,\n        capture,\n        passive,\n        weak);\n      this[kEvents].set(type, root);\n      return;\n    }\n\n    let handler = root.next;\n    let previous = root;\n\n    // We have to walk the linked list to see if we have a match\n    while (handler !== undefined && !handler.same(listener, capture)) {\n      previous = handler;\n      handler = handler.next;\n    }\n\n    if (handler !== undefined) { // Duplicate! Ignore\n      return;\n    }\n\n    new Listener(this, type, previous, listener, once, capture, passive,\n                 isNodeStyleListener, weak, resistStopPropagation);\n    root.size++;\n    root.resistStopPropagation ||= Boolean(resistStopPropagation);\n    this[kNewListener](root.size, type, listener, once, capture, passive, weak);\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @param {{\n   *   capture?: boolean,\n   * }} [options]\n   */\n  removeEventListener(type, listener, options = kEmptyObject) {\n    if (!isEventTarget(this))\n      throw new ERR_INVALID_THIS('EventTarget');\n    if (arguments.length < 2)\n      throw new ERR_MISSING_ARGS('type', 'listener');\n    if (!validateEventListener(listener))\n      return;\n\n    type = webidl.converters.DOMString(type);\n    const capture = options?.capture === true;\n\n    const root = this[kEvents].get(type);\n    if (root === undefined || root.next === undefined)\n      return;\n\n    let handler = root.next;\n    while (handler !== undefined) {\n      if (handler.same(listener, capture)) {\n        handler.remove();\n        root.size--;\n        if (root.size === 0)\n          this[kEvents].delete(type);\n        this[kRemoveListener](root.size, type, listener, capture);\n        break;\n      }\n      handler = handler.next;\n    }\n  }\n\n  [kRemoveWeakListenerHelper](type, listener) {\n    const root = this[kEvents].get(type);\n    if (root === undefined || root.next === undefined)\n      return;\n\n    const capture = listener.capture === true;\n\n    let handler = root.next;\n    while (handler !== undefined) {\n      if (handler === listener) {\n        handler.remove();\n        root.size--;\n        if (root.size === 0)\n          this[kEvents].delete(type);\n        // Undefined is passed as the listener as the listener was GCed\n        this[kRemoveListener](root.size, type, undefined, capture);\n        break;\n      }\n      handler = handler.next;\n    }\n  }\n\n  /**\n   * @param {Event} event\n   */\n  dispatchEvent(event) {\n    if (!isEventTarget(this))\n      throw new ERR_INVALID_THIS('EventTarget');\n    if (arguments.length < 1)\n      throw new ERR_MISSING_ARGS('event');\n\n    if (!(event instanceof Event))\n      throw new ERR_INVALID_ARG_TYPE('event', 'Event', event);\n\n    if (event[kIsBeingDispatched])\n      throw new ERR_EVENT_RECURSION(event.type);\n\n    this[kHybridDispatch](event, event.type, event);\n    return event.defaultPrevented !== true;\n  }\n\n  [kHybridDispatch](nodeValue, type, event) {\n    const createEvent = () => {\n      if (event === undefined) {\n        event = this[kCreateEvent](nodeValue, type);\n        event[kTarget] = this;\n        event[kIsBeingDispatched] = true;\n      }\n      return event;\n    };\n    if (event !== undefined) {\n      event[kTarget] = this;\n      event[kIsBeingDispatched] = true;\n    }\n\n    const root = this[kEvents].get(type);\n    if (root === undefined || root.next === undefined) {\n      if (event !== undefined)\n        event[kIsBeingDispatched] = false;\n      return true;\n    }\n\n    let handler = root.next;\n    let next;\n\n    const iterationCondition = () => {\n      if (handler === undefined) {\n        return false;\n      }\n      return root.resistStopPropagation || handler.passive || event?.[kStop] !== true;\n    };\n    while (iterationCondition()) {\n      // Cache the next item in case this iteration removes the current one\n      next = handler.next;\n\n      if (handler.removed || (event?.[kStop] === true && !handler.resistStopPropagation)) {\n        // Deal with the case an event is removed while event handlers are\n        // Being processed (removeEventListener called from a listener)\n        // And the case of event.stopImmediatePropagation() being called\n        // For events not flagged as resistStopPropagation\n        handler = next;\n        continue;\n      }\n      if (handler.once) {\n        handler.remove();\n        root.size--;\n        const { listener, capture } = handler;\n        this[kRemoveListener](root.size, type, listener, capture);\n      }\n\n      let arg;\n      try {\n        if (handler.isNodeStyleListener) {\n          arg = nodeValue;\n        } else {\n          arg = createEvent();\n        }\n        const callback = handler.weak ?\n          handler.callback.deref() : handler.callback;\n        let result;\n        if (callback) {\n          if (handler.passive && !handler.isNodeStyleListener) {\n            arg[kInPassiveListener] = true;\n          }\n          result = FunctionPrototypeCall(callback, this, arg);\n          if (!handler.isNodeStyleListener) {\n            arg[kIsBeingDispatched] = false;\n          }\n        }\n        if (result !== undefined && result !== null)\n          addCatch(result);\n      } catch (err) {\n        emitUncaughtException(err);\n      } finally {\n        if (arg?.[kInPassiveListener])\n          arg[kInPassiveListener] = false;\n      }\n\n      handler = next;\n    }\n\n    if (event !== undefined)\n      event[kIsBeingDispatched] = false;\n  }\n\n  [kCreateEvent](nodeValue, type) {\n    return new CustomEvent(type, { detail: nodeValue });\n  }\n  [customInspectSymbol](depth, options) {\n    const name = this.constructor.name;\n    if (depth < 0)\n      return name;\n\n    const opts = ObjectAssign({}, options, {\n      depth: NumberIsInteger(options.depth) ? options.depth - 1 : options.depth,\n    });\n\n    return `${name} ${inspect({}, opts)}`;\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_84 = local_t2p_l8519_1755817b11_0.get()
                value_85 = value_84 == "EventTarget.prototype.addEventListener"
                if value_85:
                    try:
                        return "addEventListener(type, listener, options = kEmptyObject) {\n    if (!isEventTarget(this))\n      throw new ERR_INVALID_THIS('EventTarget');\n    if (arguments.length < 2)\n      throw new ERR_MISSING_ARGS('type', 'listener');\n\n    let once = false;\n    let capture = false;\n    let passive = false;\n    let isNodeStyleListener = false;\n    let weak = false;\n    let resistStopPropagation = false;\n\n    if (options !== kEmptyObject) {\n      // We validateOptions before the validateListener check because the spec\n      // requires us to hit getters.\n      options = validateEventListenerOptions(options);\n\n      once = options.once;\n      capture = options.capture;\n      passive = options.passive;\n      isNodeStyleListener = options.isNodeStyleListener;\n      weak = options.weak;\n      resistStopPropagation = options.resistStopPropagation;\n\n      const signal = options.signal;\n\n      validateAbortSignal(signal, 'options.signal');\n\n      if (signal) {\n        if (signal.aborted) {\n          return;\n        }\n        signal.addEventListener('abort', () => {\n          this.removeEventListener(type, listener, options);\n        }, { __proto__: null, once: true, [kWeakHandler]: this, [kResistStopPropagation]: true });\n      }\n    }\n\n    if (!validateEventListener(listener)) {\n      // The DOM silently allows passing undefined as a second argument\n      // No error code for this since it is a Warning\n      // eslint-disable-next-line no-restricted-syntax\n      const w = new Error(`addEventListener called with ${listener}` +\n                          ' which has no effect.');\n      w.name = 'AddEventListenerArgumentTypeWarning';\n      w.target = this;\n      w.type = type;\n      process.emitWarning(w);\n      return;\n    }\n\n    type = webidl.converters.DOMString(type);\n\n    let root = this[kEvents].get(type);\n\n    if (root === undefined) {\n      root = { size: 1, next: undefined, resistStopPropagation: Boolean(resistStopPropagation) };\n      // This is the first handler in our linked list.\n      new Listener(this, type, root, listener, once, capture, passive,\n                   isNodeStyleListener, weak, resistStopPropagation);\n      this[kNewListener](\n        root.size,\n        type,\n        listener,\n        once,\n        capture,\n        passive,\n        weak);\n      this[kEvents].set(type, root);\n      return;\n    }\n\n    let handler = root.next;\n    let previous = root;\n\n    // We have to walk the linked list to see if we have a match\n    while (handler !== undefined && !handler.same(listener, capture)) {\n      previous = handler;\n      handler = handler.next;\n    }\n\n    if (handler !== undefined) { // Duplicate! Ignore\n      return;\n    }\n\n    new Listener(this, type, previous, listener, once, capture, passive,\n                 isNodeStyleListener, weak, resistStopPropagation);\n    root.size++;\n    root.resistStopPropagation ||= Boolean(resistStopPropagation);\n    this[kNewListener](root.size, type, listener, once, capture, passive, weak);\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_86 = local_t2p_l8519_1755817b11_0.get()
                value_87 = value_86 == "EventTarget.prototype.removeEventListener"
                if value_87:
                    try:
                        return "removeEventListener(type, listener, options = kEmptyObject) {\n    if (!isEventTarget(this))\n      throw new ERR_INVALID_THIS('EventTarget');\n    if (arguments.length < 2)\n      throw new ERR_MISSING_ARGS('type', 'listener');\n    if (!validateEventListener(listener))\n      return;\n\n    type = webidl.converters.DOMString(type);\n    const capture = options?.capture === true;\n\n    const root = this[kEvents].get(type);\n    if (root === undefined || root.next === undefined)\n      return;\n\n    let handler = root.next;\n    while (handler !== undefined) {\n      if (handler.same(listener, capture)) {\n        handler.remove();\n        root.size--;\n        if (root.size === 0)\n          this[kEvents].delete(type);\n        this[kRemoveListener](root.size, type, listener, capture);\n        break;\n      }\n      handler = handler.next;\n    }\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_88 = local_t2p_l8519_1755817b11_0.get()
                value_89 = value_88 == "EventTarget.prototype.dispatchEvent"
                if value_89:
                    try:
                        return "dispatchEvent(event) {\n    if (!isEventTarget(this))\n      throw new ERR_INVALID_THIS('EventTarget');\n    if (arguments.length < 1)\n      throw new ERR_MISSING_ARGS('event');\n\n    if (!(event instanceof Event))\n      throw new ERR_INVALID_ARG_TYPE('event', 'Event', event);\n\n    if (event[kIsBeingDispatched])\n      throw new ERR_EVENT_RECURSION(event.type);\n\n    this[kHybridDispatch](event, event.type, event);\n    return event.defaultPrevented !== true;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_90 = local_t2p_l8519_1755817b11_0.get()
                value_91 = value_90 == "EventTarget.prototype.kNewListener"
                if value_91:
                    try:
                        return "[kNewListener](size, type, listener, once, capture, passive, weak) {\n    if (this[kMaxEventTargetListeners] > 0 &&\n        size > this[kMaxEventTargetListeners] &&\n        !this[kMaxEventTargetListenersWarned]) {\n      this[kMaxEventTargetListenersWarned] = true;\n      // No error code for this since it is a Warning\n      // eslint-disable-next-line no-restricted-syntax\n      const w = new Error('Possible EventTarget memory leak detected. ' +\n                          `${size} ${type} listeners ` +\n                          `added to ${inspect(this, { depth: -1 })}. MaxListeners is ${this[kMaxEventTargetListeners]}. Use ` +\n                          'events.setMaxListeners() to increase limit');\n      w.name = 'MaxListenersExceededWarning';\n      w.target = this;\n      w.type = type;\n      w.count = size;\n      process.emitWarning(w);\n    }\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_92 = local_t2p_l8519_1755817b11_0.get()
                value_93 = value_92 == "EventTarget.prototype.kRemoveListener"
                if value_93:
                    try:
                        return "[kRemoveListener](size, type, listener, capture) {}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_94 = local_t2p_l8519_1755817b11_0.get()
                value_95 = value_94 == "EventTarget.prototype.kRemoveWeakListenerHelper"
                if value_95:
                    try:
                        return "[kRemoveWeakListenerHelper](type, listener) {\n    const root = this[kEvents].get(type);\n    if (root === undefined || root.next === undefined)\n      return;\n\n    const capture = listener.capture === true;\n\n    let handler = root.next;\n    while (handler !== undefined) {\n      if (handler === listener) {\n        handler.remove();\n        root.size--;\n        if (root.size === 0)\n          this[kEvents].delete(type);\n        // Undefined is passed as the listener as the listener was GCed\n        this[kRemoveListener](root.size, type, undefined, capture);\n        break;\n      }\n      handler = handler.next;\n    }\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_96 = local_t2p_l8519_1755817b11_0.get()
                value_97 = value_96 == "EventTarget.prototype.nodejs.internal.kHybridDispatch"
                if value_97:
                    try:
                        return "[kHybridDispatch](nodeValue, type, event) {\n    const createEvent = () => {\n      if (event === undefined) {\n        event = this[kCreateEvent](nodeValue, type);\n        event[kTarget] = this;\n        event[kIsBeingDispatched] = true;\n      }\n      return event;\n    };\n    if (event !== undefined) {\n      event[kTarget] = this;\n      event[kIsBeingDispatched] = true;\n    }\n\n    const root = this[kEvents].get(type);\n    if (root === undefined || root.next === undefined) {\n      if (event !== undefined)\n        event[kIsBeingDispatched] = false;\n      return true;\n    }\n\n    let handler = root.next;\n    let next;\n\n    const iterationCondition = () => {\n      if (handler === undefined) {\n        return false;\n      }\n      return root.resistStopPropagation || handler.passive || event?.[kStop] !== true;\n    };\n    while (iterationCondition()) {\n      // Cache the next item in case this iteration removes the current one\n      next = handler.next;\n\n      if (handler.removed || (event?.[kStop] === true && !handler.resistStopPropagation)) {\n        // Deal with the case an event is removed while event handlers are\n        // Being processed (removeEventListener called from a listener)\n        // And the case of event.stopImmediatePropagation() being called\n        // For events not flagged as resistStopPropagation\n        handler = next;\n        continue;\n      }\n      if (handler.once) {\n        handler.remove();\n        root.size--;\n        const { listener, capture } = handler;\n        this[kRemoveListener](root.size, type, listener, capture);\n      }\n\n      let arg;\n      try {\n        if (handler.isNodeStyleListener) {\n          arg = nodeValue;\n        } else {\n          arg = createEvent();\n        }\n        const callback = handler.weak ?\n          handler.callback.deref() : handler.callback;\n        let result;\n        if (callback) {\n          if (handler.passive && !handler.isNodeStyleListener) {\n            arg[kInPassiveListener] = true;\n          }\n          result = FunctionPrototypeCall(callback, this, arg);\n          if (!handler.isNodeStyleListener) {\n            arg[kIsBeingDispatched] = false;\n          }\n        }\n        if (result !== undefined && result !== null)\n          addCatch(result);\n      } catch (err) {\n        emitUncaughtException(err);\n      } finally {\n        if (arg?.[kInPassiveListener])\n          arg[kInPassiveListener] = false;\n      }\n\n      handler = next;\n    }\n\n    if (event !== undefined)\n      event[kIsBeingDispatched] = false;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_98 = local_t2p_l8519_1755817b11_0.get()
                value_99 = value_98 == "EventTarget.prototype.kCreateEvent"
                if value_99:
                    try:
                        return "[kCreateEvent](nodeValue, type) {\n    return new CustomEvent(type, { detail: nodeValue });\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_100 = local_t2p_l8519_1755817b11_0.get()
                value_101 = value_100 == "EventTarget.prototype.nodejs.util.inspect.custom"
                if value_101:
                    try:
                        return "[customInspectSymbol](depth, options) {\n    const name = this.constructor.name;\n    if (depth < 0)\n      return name;\n\n    const opts = ObjectAssign({}, options, {\n      depth: NumberIsInteger(options.depth) ? options.depth - 1 : options.depth,\n    });\n\n    return `${name} ${inspect({}, opts)}`;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_102 = local_t2p_l8519_1755817b11_0.get()
                value_103 = value_102 == "NodeEventTarget"
                if value_103:
                    try:
                        return "class NodeEventTarget extends EventTarget {\n  static [kIsNodeEventTarget] = true;\n  static defaultMaxListeners = 10;\n\n  constructor() {\n    super();\n    initNodeEventTarget(this);\n  }\n\n  /**\n   * @param {number} n\n   */\n  setMaxListeners(n) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    EventEmitter.setMaxListeners(n, this);\n  }\n\n  /**\n   * @returns {number}\n   */\n  getMaxListeners() {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    return this[kMaxEventTargetListeners];\n  }\n\n  /**\n   * @returns {string[]}\n   */\n  eventNames() {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    return ArrayFrom(this[kEvents].keys());\n  }\n\n  /**\n   * @param {string} type\n   * @returns {number}\n   */\n  listenerCount(type) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    const root = this[kEvents].get(String(type));\n    return root !== undefined ? root.size : 0;\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @param {{\n   *   capture?: boolean,\n   * }} [options]\n   * @returns {NodeEventTarget}\n   */\n  off(type, listener, options) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.removeEventListener(type, listener, options);\n    return this;\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @param {{\n   *   capture?: boolean,\n   * }} [options]\n   * @returns {NodeEventTarget}\n   */\n  removeListener(type, listener, options) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.removeEventListener(type, listener, options);\n    return this;\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @returns {NodeEventTarget}\n   */\n  on(type, listener) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.addEventListener(type, listener, { [kIsNodeStyleListener]: true });\n    return this;\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @returns {NodeEventTarget}\n   */\n  addListener(type, listener) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.addEventListener(type, listener, { [kIsNodeStyleListener]: true });\n    return this;\n  }\n\n  /**\n   * @param {string} type\n   * @param {any} arg\n   * @returns {boolean}\n   */\n  emit(type, arg) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    validateString(type, 'type');\n    const hadListeners = this.listenerCount(type) > 0;\n    this[kHybridDispatch](arg, type);\n    return hadListeners;\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @returns {NodeEventTarget}\n   */\n  once(type, listener) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.addEventListener(type, listener,\n                          { once: true, [kIsNodeStyleListener]: true });\n    return this;\n  }\n\n  /**\n   * @param {string} [type]\n   * @returns {NodeEventTarget}\n   */\n  removeAllListeners(type) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    if (type !== undefined) {\n      this[kEvents].delete(String(type));\n    } else {\n      this[kEvents].clear();\n    }\n\n    return this;\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_104 = local_t2p_l8519_1755817b11_0.get()
                value_105 = value_104 == "NodeEventTarget.prototype.constructor"
                if value_105:
                    try:
                        return "class NodeEventTarget extends EventTarget {\n  static [kIsNodeEventTarget] = true;\n  static defaultMaxListeners = 10;\n\n  constructor() {\n    super();\n    initNodeEventTarget(this);\n  }\n\n  /**\n   * @param {number} n\n   */\n  setMaxListeners(n) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    EventEmitter.setMaxListeners(n, this);\n  }\n\n  /**\n   * @returns {number}\n   */\n  getMaxListeners() {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    return this[kMaxEventTargetListeners];\n  }\n\n  /**\n   * @returns {string[]}\n   */\n  eventNames() {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    return ArrayFrom(this[kEvents].keys());\n  }\n\n  /**\n   * @param {string} type\n   * @returns {number}\n   */\n  listenerCount(type) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    const root = this[kEvents].get(String(type));\n    return root !== undefined ? root.size : 0;\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @param {{\n   *   capture?: boolean,\n   * }} [options]\n   * @returns {NodeEventTarget}\n   */\n  off(type, listener, options) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.removeEventListener(type, listener, options);\n    return this;\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @param {{\n   *   capture?: boolean,\n   * }} [options]\n   * @returns {NodeEventTarget}\n   */\n  removeListener(type, listener, options) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.removeEventListener(type, listener, options);\n    return this;\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @returns {NodeEventTarget}\n   */\n  on(type, listener) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.addEventListener(type, listener, { [kIsNodeStyleListener]: true });\n    return this;\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @returns {NodeEventTarget}\n   */\n  addListener(type, listener) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.addEventListener(type, listener, { [kIsNodeStyleListener]: true });\n    return this;\n  }\n\n  /**\n   * @param {string} type\n   * @param {any} arg\n   * @returns {boolean}\n   */\n  emit(type, arg) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    validateString(type, 'type');\n    const hadListeners = this.listenerCount(type) > 0;\n    this[kHybridDispatch](arg, type);\n    return hadListeners;\n  }\n\n  /**\n   * @param {string} type\n   * @param {EventTargetCallback|EventListener} listener\n   * @returns {NodeEventTarget}\n   */\n  once(type, listener) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.addEventListener(type, listener,\n                          { once: true, [kIsNodeStyleListener]: true });\n    return this;\n  }\n\n  /**\n   * @param {string} [type]\n   * @returns {NodeEventTarget}\n   */\n  removeAllListeners(type) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    if (type !== undefined) {\n      this[kEvents].delete(String(type));\n    } else {\n      this[kEvents].clear();\n    }\n\n    return this;\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_106 = local_t2p_l8519_1755817b11_0.get()
                value_107 = value_106 == "NodeEventTarget.prototype.setMaxListeners"
                if value_107:
                    try:
                        return "setMaxListeners(n) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    EventEmitter.setMaxListeners(n, this);\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_108 = local_t2p_l8519_1755817b11_0.get()
                value_109 = value_108 == "NodeEventTarget.prototype.getMaxListeners"
                if value_109:
                    try:
                        return "getMaxListeners() {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    return this[kMaxEventTargetListeners];\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_110 = local_t2p_l8519_1755817b11_0.get()
                value_111 = value_110 == "NodeEventTarget.prototype.eventNames"
                if value_111:
                    try:
                        return "eventNames() {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    return ArrayFrom(this[kEvents].keys());\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_112 = local_t2p_l8519_1755817b11_0.get()
                value_113 = value_112 == "NodeEventTarget.prototype.listenerCount"
                if value_113:
                    try:
                        return "listenerCount(type) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    const root = this[kEvents].get(String(type));\n    return root !== undefined ? root.size : 0;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_114 = local_t2p_l8519_1755817b11_0.get()
                value_115 = value_114 == "NodeEventTarget.prototype.off"
                if value_115:
                    try:
                        return "off(type, listener, options) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.removeEventListener(type, listener, options);\n    return this;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_116 = local_t2p_l8519_1755817b11_0.get()
                value_117 = value_116 == "NodeEventTarget.prototype.removeListener"
                if value_117:
                    try:
                        return "removeListener(type, listener, options) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.removeEventListener(type, listener, options);\n    return this;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_118 = local_t2p_l8519_1755817b11_0.get()
                value_119 = value_118 == "NodeEventTarget.prototype.on"
                if value_119:
                    try:
                        return "on(type, listener) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.addEventListener(type, listener, { [kIsNodeStyleListener]: true });\n    return this;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_120 = local_t2p_l8519_1755817b11_0.get()
                value_121 = value_120 == "NodeEventTarget.prototype.addListener"
                if value_121:
                    try:
                        return "addListener(type, listener) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.addEventListener(type, listener, { [kIsNodeStyleListener]: true });\n    return this;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_122 = local_t2p_l8519_1755817b11_0.get()
                value_123 = value_122 == "NodeEventTarget.prototype.emit"
                if value_123:
                    try:
                        return "emit(type, arg) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    validateString(type, 'type');\n    const hadListeners = this.listenerCount(type) > 0;\n    this[kHybridDispatch](arg, type);\n    return hadListeners;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_124 = local_t2p_l8519_1755817b11_0.get()
                value_125 = value_124 == "NodeEventTarget.prototype.once"
                if value_125:
                    try:
                        return "once(type, listener) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    this.addEventListener(type, listener,\n                          { once: true, [kIsNodeStyleListener]: true });\n    return this;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_126 = local_t2p_l8519_1755817b11_0.get()
                value_127 = value_126 == "NodeEventTarget.prototype.removeAllListeners"
                if value_127:
                    try:
                        return "removeAllListeners(type) {\n    if (!isNodeEventTarget(this))\n      throw new ERR_INVALID_THIS('NodeEventTarget');\n    if (type !== undefined) {\n      this[kEvents].delete(String(type));\n    } else {\n      this[kEvents].clear();\n    }\n\n    return this;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_128 = local_t2p_l8519_1755817b11_0.get()
                value_129 = value_128 == "DOMException"
                if value_129:
                    try:
                        return "class DOMException {\n  constructor(message = '', options = 'Error') {\n    // Invokes the Error constructor to create an object with the [[ErrorData]]\n    // internal slot.\n    // eslint-disable-next-line no-restricted-syntax\n    const self = new Error();\n    // Use `new.target.prototype` to support DOMException subclasses.\n    ObjectSetPrototypeOf(self, new.target.prototype);\n    self[transfer_mode_private_symbol] = kCloneable;\n\n    if (options && typeof options === 'object') {\n      const { name } = options;\n      internalsMap.set(self, {\n        message: `${message}`,\n        name: `${name}`,\n      });\n\n      if ('cause' in options) {\n        ObjectDefineProperty(self, 'cause', {\n          __proto__: null,\n          value: options.cause,\n          configurable: true,\n          writable: true,\n          enumerable: false,\n        });\n      }\n    } else {\n      internalsMap.set(self, {\n        message: `${message}`,\n        name: `${options}`,\n      });\n    }\n    // Return the error object as the return overriding of the constructor.\n    // eslint-disable-next-line no-constructor-return\n    return self;\n  }\n\n  [messaging_clone_symbol]() {\n    // See serialization steps in https://webidl.spec.whatwg.org/#dom-domexception-domexception\n    const internals = internalsMap.get(this);\n    return {\n      data: {\n        message: internals.message,\n        name: internals.name,\n        stack: this.stack,\n      },\n      deserializeInfo: 'internal/worker/clone_dom_exception:DOMException',\n    };\n  }\n\n  [messaging_deserialize_symbol](data) {\n    // See deserialization steps in https://webidl.spec.whatwg.org/#dom-domexception-domexception\n    internalsMap.set(this, {\n      message: data.message,\n      name: data.name,\n    });\n    this.stack = data.stack;\n  }\n\n  get name() {\n    const internals = internalsMap.get(this);\n    if (internals === undefined) {\n      throwInvalidThisError(TypeError, 'DOMException');\n    }\n    return internals.name;\n  }\n\n  get message() {\n    const internals = internalsMap.get(this);\n    if (internals === undefined) {\n      throwInvalidThisError(TypeError, 'DOMException');\n    }\n    return internals.message;\n  }\n\n  get code() {\n    const internals = internalsMap.get(this);\n    if (internals === undefined) {\n      throwInvalidThisError(TypeError, 'DOMException');\n    }\n\n    if (disusedNamesSet.has(internals.name)) {\n      return 0;\n    }\n\n    const code = nameToCodeMap.get(internals.name);\n    return code === undefined ? 0 : code;\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_130 = local_t2p_l8519_1755817b11_0.get()
                value_131 = value_130 == "DOMException.prototype.constructor"
                if value_131:
                    try:
                        return "class DOMException {\n  constructor(message = '', options = 'Error') {\n    // Invokes the Error constructor to create an object with the [[ErrorData]]\n    // internal slot.\n    // eslint-disable-next-line no-restricted-syntax\n    const self = new Error();\n    // Use `new.target.prototype` to support DOMException subclasses.\n    ObjectSetPrototypeOf(self, new.target.prototype);\n    self[transfer_mode_private_symbol] = kCloneable;\n\n    if (options && typeof options === 'object') {\n      const { name } = options;\n      internalsMap.set(self, {\n        message: `${message}`,\n        name: `${name}`,\n      });\n\n      if ('cause' in options) {\n        ObjectDefineProperty(self, 'cause', {\n          __proto__: null,\n          value: options.cause,\n          configurable: true,\n          writable: true,\n          enumerable: false,\n        });\n      }\n    } else {\n      internalsMap.set(self, {\n        message: `${message}`,\n        name: `${options}`,\n      });\n    }\n    // Return the error object as the return overriding of the constructor.\n    // eslint-disable-next-line no-constructor-return\n    return self;\n  }\n\n  [messaging_clone_symbol]() {\n    // See serialization steps in https://webidl.spec.whatwg.org/#dom-domexception-domexception\n    const internals = internalsMap.get(this);\n    return {\n      data: {\n        message: internals.message,\n        name: internals.name,\n        stack: this.stack,\n      },\n      deserializeInfo: 'internal/worker/clone_dom_exception:DOMException',\n    };\n  }\n\n  [messaging_deserialize_symbol](data) {\n    // See deserialization steps in https://webidl.spec.whatwg.org/#dom-domexception-domexception\n    internalsMap.set(this, {\n      message: data.message,\n      name: data.name,\n    });\n    this.stack = data.stack;\n  }\n\n  get name() {\n    const internals = internalsMap.get(this);\n    if (internals === undefined) {\n      throwInvalidThisError(TypeError, 'DOMException');\n    }\n    return internals.name;\n  }\n\n  get message() {\n    const internals = internalsMap.get(this);\n    if (internals === undefined) {\n      throwInvalidThisError(TypeError, 'DOMException');\n    }\n    return internals.message;\n  }\n\n  get code() {\n    const internals = internalsMap.get(this);\n    if (internals === undefined) {\n      throwInvalidThisError(TypeError, 'DOMException');\n    }\n\n    if (disusedNamesSet.has(internals.name)) {\n      return 0;\n    }\n\n    const code = nameToCodeMap.get(internals.name);\n    return code === undefined ? 0 : code;\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_132 = local_t2p_l8519_1755817b11_0.get()
                value_133 = value_132 == "DOMException.prototype.name:get"
                if value_133:
                    try:
                        return "get name() {\n    const internals = internalsMap.get(this);\n    if (internals === undefined) {\n      throwInvalidThisError(TypeError, 'DOMException');\n    }\n    return internals.name;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_134 = local_t2p_l8519_1755817b11_0.get()
                value_135 = value_134 == "DOMException.prototype.message:get"
                if value_135:
                    try:
                        return "get message() {\n    const internals = internalsMap.get(this);\n    if (internals === undefined) {\n      throwInvalidThisError(TypeError, 'DOMException');\n    }\n    return internals.message;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_136 = local_t2p_l8519_1755817b11_0.get()
                value_137 = value_136 == "DOMException.prototype.code:get"
                if value_137:
                    try:
                        return "get code() {\n    const internals = internalsMap.get(this);\n    if (internals === undefined) {\n      throwInvalidThisError(TypeError, 'DOMException');\n    }\n\n    if (disusedNamesSet.has(internals.name)) {\n      return 0;\n    }\n\n    const code = nameToCodeMap.get(internals.name);\n    return code === undefined ? 0 : code;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_138 = local_t2p_l8519_1755817b11_0.get()
                value_139 = value_138 == "DOMException.prototype.messaging_clone_symbol"
                if value_139:
                    try:
                        return "[messaging_clone_symbol]() {\n    // See serialization steps in https://webidl.spec.whatwg.org/#dom-domexception-domexception\n    const internals = internalsMap.get(this);\n    return {\n      data: {\n        message: internals.message,\n        name: internals.name,\n        stack: this.stack,\n      },\n      deserializeInfo: 'internal/worker/clone_dom_exception:DOMException',\n    };\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_140 = local_t2p_l8519_1755817b11_0.get()
                value_141 = value_140 == "DOMException.prototype.messaging_deserialize_symbol"
                if value_141:
                    try:
                        return "[messaging_deserialize_symbol](data) {\n    // See deserialization steps in https://webidl.spec.whatwg.org/#dom-domexception-domexception\n    internalsMap.set(this, {\n      message: data.message,\n      name: data.name,\n    });\n    this.stack = data.stack;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_142 = local_t2p_l8519_1755817b11_0.get()
                value_143 = value_142 == "DOMException.instance.stack:get"
                if value_143:
                    try:
                        return "function () { [native code] }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_144 = local_t2p_l8519_1755817b11_0.get()
                value_145 = value_144 == "DOMException.instance.stack:set"
                if value_145:
                    try:
                        return "function () { [native code] }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_146 = local_t2p_l8519_1755817b11_0.get()
                value_147 = value_146 == "MessageChannel"
                if value_147:
                    try:
                        return "function MessageChannel() { [native code] }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_148 = local_t2p_l8519_1755817b11_0.get()
                value_149 = value_148 == "MessageChannel.prototype.constructor"
                if value_149:
                    try:
                        return "function MessageChannel() { [native code] }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_150 = local_t2p_l8519_1755817b11_0.get()
                value_151 = value_150 == "MessagePort"
                if value_151:
                    try:
                        return "function MessagePort() { [native code] }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_152 = local_t2p_l8519_1755817b11_0.get()
                value_153 = value_152 == "MessagePort.prototype.postMessage"
                if value_153:
                    try:
                        return "function postMessage() { [native code] }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_154 = local_t2p_l8519_1755817b11_0.get()
                value_155 = value_154 == "MessagePort.prototype.start"
                if value_155:
                    try:
                        return "function start() { [native code] }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_156 = local_t2p_l8519_1755817b11_0.get()
                value_157 = value_156 == "MessagePort.prototype.constructor"
                if value_157:
                    try:
                        return "function MessagePort() { [native code] }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_158 = local_t2p_l8519_1755817b11_0.get()
                value_159 = value_158 == "MessagePort.prototype.ref"
                if value_159:
                    try:
                        return "function ref() { [native code] }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_160 = local_t2p_l8519_1755817b11_0.get()
                value_161 = value_160 == "MessagePort.prototype.unref"
                if value_161:
                    try:
                        return "function unref() { [native code] }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_162 = local_t2p_l8519_1755817b11_0.get()
                value_163 = value_162 == "MessagePort.prototype.hasRef"
                if value_163:
                    try:
                        return "function hasRef() {\n  return !!FunctionPrototypeCall(MessagePortPrototype.hasRef, this);\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_164 = local_t2p_l8519_1755817b11_0.get()
                value_165 = value_164 == "MessagePort.prototype.onmessage:get"
                if value_165:
                    try:
                        return "function get() {\n    validateThisInternalField(this, kHandlers, 'EventTarget');\n    return this[kHandlers]?.get(event)?.handler ?? null;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_166 = local_t2p_l8519_1755817b11_0.get()
                value_167 = value_166 == "MessagePort.prototype.onmessage:set"
                if value_167:
                    try:
                        return "function set(value) {\n    validateThisInternalField(this, kHandlers, 'EventTarget');\n    let wrappedHandler = this[kHandlers]?.get(event);\n    if (wrappedHandler) {\n      if (typeof wrappedHandler.handler === 'function') {\n        this[kEvents].get(event).size--;\n        const size = this[kEvents].get(event).size;\n        this[kRemoveListener](size, event, wrappedHandler.handler, false);\n      }\n      wrappedHandler.handler = value;\n      if (typeof wrappedHandler.handler === 'function') {\n        this[kEvents].get(event).size++;\n        const size = this[kEvents].get(event).size;\n        this[kNewListener](size, event, value, false, false, false, false);\n      }\n    } else {\n      wrappedHandler = makeEventHandler(value);\n      this.addEventListener(event, wrappedHandler);\n    }\n    this[kHandlers].set(event, wrappedHandler);\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_168 = local_t2p_l8519_1755817b11_0.get()
                value_169 = value_168 == "MessagePort.prototype.onmessageerror:get"
                if value_169:
                    try:
                        return "function get() {\n    validateThisInternalField(this, kHandlers, 'EventTarget');\n    return this[kHandlers]?.get(event)?.handler ?? null;\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_170 = local_t2p_l8519_1755817b11_0.get()
                value_171 = value_170 == "MessagePort.prototype.onmessageerror:set"
                if value_171:
                    try:
                        return "function set(value) {\n    validateThisInternalField(this, kHandlers, 'EventTarget');\n    let wrappedHandler = this[kHandlers]?.get(event);\n    if (wrappedHandler) {\n      if (typeof wrappedHandler.handler === 'function') {\n        this[kEvents].get(event).size--;\n        const size = this[kEvents].get(event).size;\n        this[kRemoveListener](size, event, wrappedHandler.handler, false);\n      }\n      wrappedHandler.handler = value;\n      if (typeof wrappedHandler.handler === 'function') {\n        this[kEvents].get(event).size++;\n        const size = this[kEvents].get(event).size;\n        this[kNewListener](size, event, value, false, false, false, false);\n      }\n    } else {\n      wrappedHandler = makeEventHandler(value);\n      this.addEventListener(event, wrappedHandler);\n    }\n    this[kHandlers].set(event, wrappedHandler);\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_172 = local_t2p_l8519_1755817b11_0.get()
                value_173 = value_172 == "MessagePort.prototype.close"
                if value_173:
                    try:
                        return "function close(cb) {\n  if (typeof cb === 'function')\n    this.once('close', cb);\n  FunctionPrototypeCall(MessagePortPrototype.close, this);\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_174 = local_t2p_l8519_1755817b11_0.get()
                value_175 = value_174 == "MessagePort.prototype.kCreateEvent"
                if value_175:
                    try:
                        return "function(data, type) {\n      if (type !== 'message' && type !== 'messageerror') {\n        return ReflectApply(originalCreateEvent, this, arguments);\n      }\n      const ports = this[kCurrentlyReceivingPorts];\n      this[kCurrentlyReceivingPorts] = undefined;\n      return lazyMessageEvent(type, { data, ports });\n    }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_176 = local_t2p_l8519_1755817b11_0.get()
                value_177 = value_176 == "MessagePort.prototype.oninit"
                if value_177:
                    try:
                        return "function oninit() {\n  initNodeEventTarget(this);\n  setupPortReferencing(this, this, 'message');\n  this[kCurrentlyReceivingPorts] = undefined;\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_178 = local_t2p_l8519_1755817b11_0.get()
                value_179 = value_178 == "MessagePort.prototype.handle_onclose"
                if value_179:
                    try:
                        return "function onclose() {\n  this.dispatchEvent(new MessagePortCloseEvent());\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_180 = local_t2p_l8519_1755817b11_0.get()
                value_181 = value_180 == "MessagePort.prototype.nodejs.util.inspect.custom"
                if value_181:
                    try:
                        return "function inspect() {  // eslint-disable-line func-name-matching\n    let ref;\n    try {\n      // This may throw when `this` does not refer to a native object,\n      // e.g. when accessing the prototype directly.\n      ref = FunctionPrototypeCall(MessagePortPrototype.hasRef, this);\n    } catch { return this; }\n    return ObjectAssign({ __proto__: MessagePort.prototype },\n                        ref === undefined ? {\n                          active: false,\n                        } : {\n                          active: true,\n                          refed: ref,\n                        },\n                        this);\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_182 = local_t2p_l8519_1755817b11_0.get()
                value_183 = value_182 == "MessagePort.instance.kNewListener"
                if value_183:
                    try:
                        return "function(size, type, ...args) {\n    if (type === eventName) newListener(size - 1);\n    return ReflectApply(origNewListener, this, arguments);\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_184 = local_t2p_l8519_1755817b11_0.get()
                value_185 = value_184 == "MessagePort.instance.kRemoveListener"
                if value_185:
                    try:
                        return "function(size, type, ...args) {\n    if (type === eventName) removeListener(size);\n    return ReflectApply(origRemoveListener, this, arguments);\n  }"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_186 = local_t2p_l8519_1755817b11_0.get()
                value_187 = value_186 == "MessagePortCloseEvent"
                if value_187:
                    try:
                        return "class MessagePortCloseEvent extends Event {\n  constructor() {\n    super('close');\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_188 = local_t2p_l8519_1755817b11_0.get()
                value_189 = value_188 == "MessagePortCloseEvent.prototype.constructor"
                if value_189:
                    try:
                        return "class MessagePortCloseEvent extends Event {\n  constructor() {\n    super('close');\n  }\n}"
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                return ""
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_event_metadata_ts_eventNativeProp_bf24144919 = False
def fn_t2p_rt_event_metadata_ts_eventNativeProp_bf24144919(state, local_t2p_l8520_639fde0238_0):
    "Generated function: fn_t2p_rt_event_metadata_ts_eventNativeProp_bf24144919"
    global _linked_fn_t2p_rt_event_metadata_ts_eventNativeProp_bf24144919, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_event_metadata_ts_eventNativeProp_bf24144919:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_event_metadata_ts_eventNativeProp_bf24144919 = True
    with state._heap.frame(state, (local_t2p_l8520_639fde0238_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8520_639fde0238_0.get()
                value_3 = value_2 == "Event"
                if value_3:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_4 = -(1.0)
                                        value_5 = 1.0
                                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_5,))
                                        value_7 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("length", value_4, False, True, False, False, True, value_6, "", "", "")
                                        local_t2p_l8521_b842bf64ef_7 = _roots.bind(_Cell(value_7))
                                    finally:
                                        _roots.heap.poll()
                                    value_9 = _roots.keep(local_t2p_l8521_b842bf64ef_7)
                                    value_10 = _roots.keep(value_9)
                                value_11 = _Cell(value_10)
                                _roots.operands[-1].append(value_11)
                                with _roots.heap.scope_context:
                                    try:
                                        value_12 = -(1.0)
                                        value_13 = "Event"
                                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_13,))
                                        value_15 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("name", value_12, False, True, False, False, True, value_14, "", "", "")
                                        local_t2p_l8522_6bbd202470_15 = _roots.bind(_Cell(value_15))
                                    finally:
                                        _roots.heap.poll()
                                    value_17 = _roots.keep(local_t2p_l8522_6bbd202470_15)
                                    value_18 = _roots.keep(value_17)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                with _roots.heap.scope_context:
                                    try:
                                        value_20 = -(1.0)
                                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_22 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("prototype", value_20, False, False, False, False, False, value_21, "", "", "")
                                        local_t2p_l8523_dfc41cbc03_22 = _roots.bind(_Cell(value_22))
                                    finally:
                                        _roots.heap.poll()
                                    value_24 = _roots.keep(local_t2p_l8523_dfc41cbc03_22)
                                    value_25 = _roots.keep(value_24)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                with _roots.heap.scope_context:
                                    try:
                                        value_27 = -(1.0)
                                        value_28 = 0.0
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_28,))
                                        value_30 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NONE", value_27, True, False, False, False, True, value_29, "", "", "")
                                        local_t2p_l8524_34d2833a1b_30 = _roots.bind(_Cell(value_30))
                                    finally:
                                        _roots.heap.poll()
                                    value_32 = _roots.keep(local_t2p_l8524_34d2833a1b_30)
                                    value_33 = _roots.keep(value_32)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = -(1.0)
                                        value_36 = 1.0
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_36,))
                                        value_38 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("CAPTURING_PHASE", value_35, True, False, False, False, True, value_37, "", "", "")
                                        local_t2p_l8525_cb8b8b7b20_38 = _roots.bind(_Cell(value_38))
                                    finally:
                                        _roots.heap.poll()
                                    value_40 = _roots.keep(local_t2p_l8525_cb8b8b7b20_38)
                                    value_41 = _roots.keep(value_40)
                                value_42 = _Cell(value_41)
                                _roots.operands[-1].append(value_42)
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = -(1.0)
                                        value_44 = 2.0
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_44,))
                                        value_46 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("AT_TARGET", value_43, True, False, False, False, True, value_45, "", "", "")
                                        local_t2p_l8526_d1b257e8cf_46 = _roots.bind(_Cell(value_46))
                                    finally:
                                        _roots.heap.poll()
                                    value_48 = _roots.keep(local_t2p_l8526_d1b257e8cf_46)
                                    value_49 = _roots.keep(value_48)
                                value_50 = _Cell(value_49)
                                _roots.operands[-1].append(value_50)
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = -(1.0)
                                        value_52 = 3.0
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_52,))
                                        value_54 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("BUBBLING_PHASE", value_51, True, False, False, False, True, value_53, "", "", "")
                                        local_t2p_l8527_a31d3d5c56_54 = _roots.bind(_Cell(value_54))
                                    finally:
                                        _roots.heap.poll()
                                    value_56 = _roots.keep(local_t2p_l8527_a31d3d5c56_54)
                                    value_57 = _roots.keep(value_56)
                                value_58 = _Cell(value_57)
                                _roots.operands[-1].append(value_58)
                                value_59 = _roots.keep(_Vector([value_11, value_19, value_26, value_34, value_42, value_50, value_58], 7))
                                local_t2p_l8528_e1ec2b8bc4_59 = _roots.bind(_Cell(value_59))
                            value_61 = _roots.keep(local_t2p_l8528_e1ec2b8bc4_59)
                            value_62 = _roots.keep(value_61)
                        _roots.operands[0].append(value_62)
                        return value_62
                else:
                    pass
            with _roots.heap.statement_context:
                value_63 = local_t2p_l8520_639fde0238_0.get()
                value_64 = value_63 == "Event.prototype"
                if value_64:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_65 = -(1.0)
                                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_67 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("constructor", value_65, False, True, True, False, False, value_66, "Event.prototype.constructor", "", "")
                                        local_t2p_l8529_592c5d5770_67 = _roots.bind(_Cell(value_67))
                                    finally:
                                        _roots.heap.poll()
                                    value_69 = _roots.keep(local_t2p_l8529_592c5d5770_67)
                                    value_70 = _roots.keep(value_69)
                                value_71 = _Cell(value_70)
                                _roots.operands[-1].append(value_71)
                                with _roots.heap.scope_context:
                                    try:
                                        value_72 = -(1.0)
                                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_74 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("initEvent", value_72, True, True, True, False, False, value_73, "Event.prototype.initEvent", "", "")
                                        local_t2p_l8530_fdd5bf1bba_74 = _roots.bind(_Cell(value_74))
                                    finally:
                                        _roots.heap.poll()
                                    value_76 = _roots.keep(local_t2p_l8530_fdd5bf1bba_74)
                                    value_77 = _roots.keep(value_76)
                                value_78 = _Cell(value_77)
                                _roots.operands[-1].append(value_78)
                                with _roots.heap.scope_context:
                                    try:
                                        value_79 = -(1.0)
                                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_81 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("stopImmediatePropagation", value_79, True, True, True, False, False, value_80, "Event.prototype.stopImmediatePropagation", "", "")
                                        local_t2p_l8531_d4bf2c92f6_81 = _roots.bind(_Cell(value_81))
                                    finally:
                                        _roots.heap.poll()
                                    value_83 = _roots.keep(local_t2p_l8531_d4bf2c92f6_81)
                                    value_84 = _roots.keep(value_83)
                                value_85 = _Cell(value_84)
                                _roots.operands[-1].append(value_85)
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = -(1.0)
                                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_88 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("preventDefault", value_86, True, True, True, False, False, value_87, "Event.prototype.preventDefault", "", "")
                                        local_t2p_l8532_cb25bd3552_88 = _roots.bind(_Cell(value_88))
                                    finally:
                                        _roots.heap.poll()
                                    value_90 = _roots.keep(local_t2p_l8532_cb25bd3552_88)
                                    value_91 = _roots.keep(value_90)
                                value_92 = _Cell(value_91)
                                _roots.operands[-1].append(value_92)
                                with _roots.heap.scope_context:
                                    try:
                                        value_93 = -(1.0)
                                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_95 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("target", value_93, True, True, False, True, False, value_94, "", "Event.prototype.target:get", "")
                                        local_t2p_l8533_398584875b_95 = _roots.bind(_Cell(value_95))
                                    finally:
                                        _roots.heap.poll()
                                    value_97 = _roots.keep(local_t2p_l8533_398584875b_95)
                                    value_98 = _roots.keep(value_97)
                                value_99 = _Cell(value_98)
                                _roots.operands[-1].append(value_99)
                                with _roots.heap.scope_context:
                                    try:
                                        value_100 = -(1.0)
                                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_102 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("currentTarget", value_100, True, True, False, True, False, value_101, "", "Event.prototype.currentTarget:get", "")
                                        local_t2p_l8534_4e021badc9_102 = _roots.bind(_Cell(value_102))
                                    finally:
                                        _roots.heap.poll()
                                    value_104 = _roots.keep(local_t2p_l8534_4e021badc9_102)
                                    value_105 = _roots.keep(value_104)
                                value_106 = _Cell(value_105)
                                _roots.operands[-1].append(value_106)
                                with _roots.heap.scope_context:
                                    try:
                                        value_107 = -(1.0)
                                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_109 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("srcElement", value_107, True, True, False, True, False, value_108, "", "Event.prototype.srcElement:get", "")
                                        local_t2p_l8535_d87360946a_109 = _roots.bind(_Cell(value_109))
                                    finally:
                                        _roots.heap.poll()
                                    value_111 = _roots.keep(local_t2p_l8535_d87360946a_109)
                                    value_112 = _roots.keep(value_111)
                                value_113 = _Cell(value_112)
                                _roots.operands[-1].append(value_113)
                                with _roots.heap.scope_context:
                                    try:
                                        value_114 = -(1.0)
                                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_116 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("type", value_114, True, True, False, True, False, value_115, "", "Event.prototype.type:get", "")
                                        local_t2p_l8536_934b69e37e_116 = _roots.bind(_Cell(value_116))
                                    finally:
                                        _roots.heap.poll()
                                    value_118 = _roots.keep(local_t2p_l8536_934b69e37e_116)
                                    value_119 = _roots.keep(value_118)
                                value_120 = _Cell(value_119)
                                _roots.operands[-1].append(value_120)
                                with _roots.heap.scope_context:
                                    try:
                                        value_121 = -(1.0)
                                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_123 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("cancelable", value_121, True, True, False, True, False, value_122, "", "Event.prototype.cancelable:get", "")
                                        local_t2p_l8537_3d3a7acf51_123 = _roots.bind(_Cell(value_123))
                                    finally:
                                        _roots.heap.poll()
                                    value_125 = _roots.keep(local_t2p_l8537_3d3a7acf51_123)
                                    value_126 = _roots.keep(value_125)
                                value_127 = _Cell(value_126)
                                _roots.operands[-1].append(value_127)
                                with _roots.heap.scope_context:
                                    try:
                                        value_128 = -(1.0)
                                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_130 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("defaultPrevented", value_128, True, True, False, True, False, value_129, "", "Event.prototype.defaultPrevented:get", "")
                                        local_t2p_l8538_37de640bc0_130 = _roots.bind(_Cell(value_130))
                                    finally:
                                        _roots.heap.poll()
                                    value_132 = _roots.keep(local_t2p_l8538_37de640bc0_130)
                                    value_133 = _roots.keep(value_132)
                                value_134 = _Cell(value_133)
                                _roots.operands[-1].append(value_134)
                                with _roots.heap.scope_context:
                                    try:
                                        value_135 = -(1.0)
                                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_137 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("timeStamp", value_135, True, True, False, True, False, value_136, "", "Event.prototype.timeStamp:get", "")
                                        local_t2p_l8539_9b22c7a542_137 = _roots.bind(_Cell(value_137))
                                    finally:
                                        _roots.heap.poll()
                                    value_139 = _roots.keep(local_t2p_l8539_9b22c7a542_137)
                                    value_140 = _roots.keep(value_139)
                                value_141 = _Cell(value_140)
                                _roots.operands[-1].append(value_141)
                                with _roots.heap.scope_context:
                                    try:
                                        value_142 = -(1.0)
                                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_144 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("composedPath", value_142, True, True, True, False, False, value_143, "Event.prototype.composedPath", "", "")
                                        local_t2p_l8540_1ca609cbf3_144 = _roots.bind(_Cell(value_144))
                                    finally:
                                        _roots.heap.poll()
                                    value_146 = _roots.keep(local_t2p_l8540_1ca609cbf3_144)
                                    value_147 = _roots.keep(value_146)
                                value_148 = _Cell(value_147)
                                _roots.operands[-1].append(value_148)
                                with _roots.heap.scope_context:
                                    try:
                                        value_149 = -(1.0)
                                        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_151 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("returnValue", value_149, True, True, False, True, False, value_150, "", "Event.prototype.returnValue:get", "Event.prototype.returnValue:set")
                                        local_t2p_l8541_8ae9e60167_151 = _roots.bind(_Cell(value_151))
                                    finally:
                                        _roots.heap.poll()
                                    value_153 = _roots.keep(local_t2p_l8541_8ae9e60167_151)
                                    value_154 = _roots.keep(value_153)
                                value_155 = _Cell(value_154)
                                _roots.operands[-1].append(value_155)
                                with _roots.heap.scope_context:
                                    try:
                                        value_156 = -(1.0)
                                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_158 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("bubbles", value_156, True, True, False, True, False, value_157, "", "Event.prototype.bubbles:get", "")
                                        local_t2p_l8542_54f35f6e6c_158 = _roots.bind(_Cell(value_158))
                                    finally:
                                        _roots.heap.poll()
                                    value_160 = _roots.keep(local_t2p_l8542_54f35f6e6c_158)
                                    value_161 = _roots.keep(value_160)
                                value_162 = _Cell(value_161)
                                _roots.operands[-1].append(value_162)
                                with _roots.heap.scope_context:
                                    try:
                                        value_163 = -(1.0)
                                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_165 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("composed", value_163, True, True, False, True, False, value_164, "", "Event.prototype.composed:get", "")
                                        local_t2p_l8543_2d45bc8b64_165 = _roots.bind(_Cell(value_165))
                                    finally:
                                        _roots.heap.poll()
                                    value_167 = _roots.keep(local_t2p_l8543_2d45bc8b64_165)
                                    value_168 = _roots.keep(value_167)
                                value_169 = _Cell(value_168)
                                _roots.operands[-1].append(value_169)
                                with _roots.heap.scope_context:
                                    try:
                                        value_170 = -(1.0)
                                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_172 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("eventPhase", value_170, True, True, False, True, False, value_171, "", "Event.prototype.eventPhase:get", "")
                                        local_t2p_l8544_87c517df1c_172 = _roots.bind(_Cell(value_172))
                                    finally:
                                        _roots.heap.poll()
                                    value_174 = _roots.keep(local_t2p_l8544_87c517df1c_172)
                                    value_175 = _roots.keep(value_174)
                                value_176 = _Cell(value_175)
                                _roots.operands[-1].append(value_176)
                                with _roots.heap.scope_context:
                                    try:
                                        value_177 = -(1.0)
                                        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_179 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("cancelBubble", value_177, True, True, False, True, False, value_178, "", "Event.prototype.cancelBubble:get", "Event.prototype.cancelBubble:set")
                                        local_t2p_l8545_201e447824_179 = _roots.bind(_Cell(value_179))
                                    finally:
                                        _roots.heap.poll()
                                    value_181 = _roots.keep(local_t2p_l8545_201e447824_179)
                                    value_182 = _roots.keep(value_181)
                                value_183 = _Cell(value_182)
                                _roots.operands[-1].append(value_183)
                                with _roots.heap.scope_context:
                                    try:
                                        value_184 = -(1.0)
                                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_186 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("stopPropagation", value_184, True, True, True, False, False, value_185, "Event.prototype.stopPropagation", "", "")
                                        local_t2p_l8546_d21a5049cb_186 = _roots.bind(_Cell(value_186))
                                    finally:
                                        _roots.heap.poll()
                                    value_188 = _roots.keep(local_t2p_l8546_d21a5049cb_186)
                                    value_189 = _roots.keep(value_188)
                                value_190 = _Cell(value_189)
                                _roots.operands[-1].append(value_190)
                                with _roots.heap.scope_context:
                                    try:
                                        value_191 = -(1.0)
                                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_193 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("isTrusted", value_191, True, False, False, True, False, value_192, "", "Event.prototype.isTrusted:get", "")
                                        local_t2p_l8547_e62251bdf6_193 = _roots.bind(_Cell(value_193))
                                    finally:
                                        _roots.heap.poll()
                                    value_195 = _roots.keep(local_t2p_l8547_e62251bdf6_193)
                                    value_196 = _roots.keep(value_195)
                                value_197 = _Cell(value_196)
                                _roots.operands[-1].append(value_197)
                                with _roots.heap.scope_context:
                                    try:
                                        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_199 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 22.0, False, True, True, False, False, value_198, "Event.prototype.nodejs.util.inspect.custom", "", "")
                                        local_t2p_l8548_43a19f3b16_199 = _roots.bind(_Cell(value_199))
                                    finally:
                                        _roots.heap.poll()
                                    value_201 = _roots.keep(local_t2p_l8548_43a19f3b16_199)
                                    value_202 = _roots.keep(value_201)
                                value_203 = _Cell(value_202)
                                _roots.operands[-1].append(value_203)
                                with _roots.heap.scope_context:
                                    try:
                                        value_204 = "Event"
                                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_204,))
                                        value_206 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 23.0, False, True, False, False, True, value_205, "", "", "")
                                        local_t2p_l8549_8c91d664a1_206 = _roots.bind(_Cell(value_206))
                                    finally:
                                        _roots.heap.poll()
                                    value_208 = _roots.keep(local_t2p_l8549_8c91d664a1_206)
                                    value_209 = _roots.keep(value_208)
                                value_210 = _Cell(value_209)
                                _roots.operands[-1].append(value_210)
                                value_211 = _roots.keep(_Vector([value_71, value_78, value_85, value_92, value_99, value_106, value_113, value_120, value_127, value_134, value_141, value_148, value_155, value_162, value_169, value_176, value_183, value_190, value_197, value_203, value_210], 21))
                                local_t2p_l8550_fe1d1046a9_211 = _roots.bind(_Cell(value_211))
                            value_213 = _roots.keep(local_t2p_l8550_fe1d1046a9_211)
                            value_214 = _roots.keep(value_213)
                        _roots.operands[0].append(value_214)
                        return value_214
                else:
                    pass
            with _roots.heap.statement_context:
                value_215 = local_t2p_l8520_639fde0238_0.get()
                value_216 = value_215 == "CustomEvent"
                if value_216:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_217 = -(1.0)
                                        value_218 = 1.0
                                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_218,))
                                        value_220 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("length", value_217, False, True, False, False, True, value_219, "", "", "")
                                        local_t2p_l8551_0522cdc1a6_220 = _roots.bind(_Cell(value_220))
                                    finally:
                                        _roots.heap.poll()
                                    value_222 = _roots.keep(local_t2p_l8551_0522cdc1a6_220)
                                    value_223 = _roots.keep(value_222)
                                value_224 = _Cell(value_223)
                                _roots.operands[-1].append(value_224)
                                with _roots.heap.scope_context:
                                    try:
                                        value_225 = -(1.0)
                                        value_226 = "CustomEvent"
                                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_226,))
                                        value_228 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("name", value_225, False, True, False, False, True, value_227, "", "", "")
                                        local_t2p_l8552_0076a31652_228 = _roots.bind(_Cell(value_228))
                                    finally:
                                        _roots.heap.poll()
                                    value_230 = _roots.keep(local_t2p_l8552_0076a31652_228)
                                    value_231 = _roots.keep(value_230)
                                value_232 = _Cell(value_231)
                                _roots.operands[-1].append(value_232)
                                with _roots.heap.scope_context:
                                    try:
                                        value_233 = -(1.0)
                                        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_235 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("prototype", value_233, False, False, False, False, False, value_234, "", "", "")
                                        local_t2p_l8553_78b7cd115b_235 = _roots.bind(_Cell(value_235))
                                    finally:
                                        _roots.heap.poll()
                                    value_237 = _roots.keep(local_t2p_l8553_78b7cd115b_235)
                                    value_238 = _roots.keep(value_237)
                                value_239 = _Cell(value_238)
                                _roots.operands[-1].append(value_239)
                                value_240 = _roots.keep(_Vector([value_224, value_232, value_239], 3))
                                local_t2p_l8554_dd6d9089eb_240 = _roots.bind(_Cell(value_240))
                            value_242 = _roots.keep(local_t2p_l8554_dd6d9089eb_240)
                            value_243 = _roots.keep(value_242)
                        _roots.operands[0].append(value_243)
                        return value_243
                else:
                    pass
            with _roots.heap.statement_context:
                value_244 = local_t2p_l8520_639fde0238_0.get()
                value_245 = value_244 == "CustomEvent.prototype"
                if value_245:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_246 = -(1.0)
                                        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_248 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("constructor", value_246, False, True, True, False, False, value_247, "CustomEvent.prototype.constructor", "", "")
                                        local_t2p_l8555_9d5322d3ae_248 = _roots.bind(_Cell(value_248))
                                    finally:
                                        _roots.heap.poll()
                                    value_250 = _roots.keep(local_t2p_l8555_9d5322d3ae_248)
                                    value_251 = _roots.keep(value_250)
                                value_252 = _Cell(value_251)
                                _roots.operands[-1].append(value_252)
                                with _roots.heap.scope_context:
                                    try:
                                        value_253 = -(1.0)
                                        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_255 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("detail", value_253, True, True, False, True, False, value_254, "", "CustomEvent.prototype.detail:get", "")
                                        local_t2p_l8556_adf33a457f_255 = _roots.bind(_Cell(value_255))
                                    finally:
                                        _roots.heap.poll()
                                    value_257 = _roots.keep(local_t2p_l8556_adf33a457f_255)
                                    value_258 = _roots.keep(value_257)
                                value_259 = _Cell(value_258)
                                _roots.operands[-1].append(value_259)
                                with _roots.heap.scope_context:
                                    try:
                                        value_260 = "CustomEvent"
                                        value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_260,))
                                        value_262 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 23.0, False, True, False, False, True, value_261, "", "", "")
                                        local_t2p_l8557_af953ecad7_262 = _roots.bind(_Cell(value_262))
                                    finally:
                                        _roots.heap.poll()
                                    value_264 = _roots.keep(local_t2p_l8557_af953ecad7_262)
                                    value_265 = _roots.keep(value_264)
                                value_266 = _Cell(value_265)
                                _roots.operands[-1].append(value_266)
                                value_267 = _roots.keep(_Vector([value_252, value_259, value_266], 3))
                                local_t2p_l8558_f8c64aa524_267 = _roots.bind(_Cell(value_267))
                            value_269 = _roots.keep(local_t2p_l8558_f8c64aa524_267)
                            value_270 = _roots.keep(value_269)
                        _roots.operands[0].append(value_270)
                        return value_270
                else:
                    pass
            with _roots.heap.statement_context:
                value_271 = local_t2p_l8520_639fde0238_0.get()
                value_272 = value_271 == "MessageEvent"
                if value_272:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_273 = -(1.0)
                                        value_274 = 1.0
                                        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_274,))
                                        value_276 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("length", value_273, False, True, False, False, True, value_275, "", "", "")
                                        local_t2p_l8559_78b26d2e27_276 = _roots.bind(_Cell(value_276))
                                    finally:
                                        _roots.heap.poll()
                                    value_278 = _roots.keep(local_t2p_l8559_78b26d2e27_276)
                                    value_279 = _roots.keep(value_278)
                                value_280 = _Cell(value_279)
                                _roots.operands[-1].append(value_280)
                                with _roots.heap.scope_context:
                                    try:
                                        value_281 = -(1.0)
                                        value_282 = "MessageEvent"
                                        value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_282,))
                                        value_284 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("name", value_281, False, True, False, False, True, value_283, "", "", "")
                                        local_t2p_l8560_9c0e0261b8_284 = _roots.bind(_Cell(value_284))
                                    finally:
                                        _roots.heap.poll()
                                    value_286 = _roots.keep(local_t2p_l8560_9c0e0261b8_284)
                                    value_287 = _roots.keep(value_286)
                                value_288 = _Cell(value_287)
                                _roots.operands[-1].append(value_288)
                                with _roots.heap.scope_context:
                                    try:
                                        value_289 = -(1.0)
                                        value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_291 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("prototype", value_289, False, False, False, False, False, value_290, "", "", "")
                                        local_t2p_l8561_2c643cedb0_291 = _roots.bind(_Cell(value_291))
                                    finally:
                                        _roots.heap.poll()
                                    value_293 = _roots.keep(local_t2p_l8561_2c643cedb0_291)
                                    value_294 = _roots.keep(value_293)
                                value_295 = _Cell(value_294)
                                _roots.operands[-1].append(value_295)
                                value_296 = _roots.keep(_Vector([value_280, value_288, value_295], 3))
                                local_t2p_l8562_3f5d0bc098_296 = _roots.bind(_Cell(value_296))
                            value_298 = _roots.keep(local_t2p_l8562_3f5d0bc098_296)
                            value_299 = _roots.keep(value_298)
                        _roots.operands[0].append(value_299)
                        return value_299
                else:
                    pass
            with _roots.heap.statement_context:
                value_300 = local_t2p_l8520_639fde0238_0.get()
                value_301 = value_300 == "MessageEvent.prototype"
                if value_301:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_302 = -(1.0)
                                        value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_304 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("constructor", value_302, False, True, True, False, False, value_303, "MessageEvent.prototype.constructor", "", "")
                                        local_t2p_l8563_6b0636e79c_304 = _roots.bind(_Cell(value_304))
                                    finally:
                                        _roots.heap.poll()
                                    value_306 = _roots.keep(local_t2p_l8563_6b0636e79c_304)
                                    value_307 = _roots.keep(value_306)
                                value_308 = _Cell(value_307)
                                _roots.operands[-1].append(value_308)
                                with _roots.heap.scope_context:
                                    try:
                                        value_309 = -(1.0)
                                        value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_311 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("data", value_309, True, True, False, True, False, value_310, "", "MessageEvent.prototype.data:get", "")
                                        local_t2p_l8564_768d94ad2c_311 = _roots.bind(_Cell(value_311))
                                    finally:
                                        _roots.heap.poll()
                                    value_313 = _roots.keep(local_t2p_l8564_768d94ad2c_311)
                                    value_314 = _roots.keep(value_313)
                                value_315 = _Cell(value_314)
                                _roots.operands[-1].append(value_315)
                                with _roots.heap.scope_context:
                                    try:
                                        value_316 = -(1.0)
                                        value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_318 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("origin", value_316, True, True, False, True, False, value_317, "", "MessageEvent.prototype.origin:get", "")
                                        local_t2p_l8565_02a009a932_318 = _roots.bind(_Cell(value_318))
                                    finally:
                                        _roots.heap.poll()
                                    value_320 = _roots.keep(local_t2p_l8565_02a009a932_318)
                                    value_321 = _roots.keep(value_320)
                                value_322 = _Cell(value_321)
                                _roots.operands[-1].append(value_322)
                                with _roots.heap.scope_context:
                                    try:
                                        value_323 = -(1.0)
                                        value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_325 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("lastEventId", value_323, True, True, False, True, False, value_324, "", "MessageEvent.prototype.lastEventId:get", "")
                                        local_t2p_l8566_1c1d94160a_325 = _roots.bind(_Cell(value_325))
                                    finally:
                                        _roots.heap.poll()
                                    value_327 = _roots.keep(local_t2p_l8566_1c1d94160a_325)
                                    value_328 = _roots.keep(value_327)
                                value_329 = _Cell(value_328)
                                _roots.operands[-1].append(value_329)
                                with _roots.heap.scope_context:
                                    try:
                                        value_330 = -(1.0)
                                        value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_332 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("source", value_330, True, True, False, True, False, value_331, "", "MessageEvent.prototype.source:get", "")
                                        local_t2p_l8567_1acd070a8d_332 = _roots.bind(_Cell(value_332))
                                    finally:
                                        _roots.heap.poll()
                                    value_334 = _roots.keep(local_t2p_l8567_1acd070a8d_332)
                                    value_335 = _roots.keep(value_334)
                                value_336 = _Cell(value_335)
                                _roots.operands[-1].append(value_336)
                                with _roots.heap.scope_context:
                                    try:
                                        value_337 = -(1.0)
                                        value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_339 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("ports", value_337, True, True, False, True, False, value_338, "", "MessageEvent.prototype.ports:get", "")
                                        local_t2p_l8568_5ea1dd7375_339 = _roots.bind(_Cell(value_339))
                                    finally:
                                        _roots.heap.poll()
                                    value_341 = _roots.keep(local_t2p_l8568_5ea1dd7375_339)
                                    value_342 = _roots.keep(value_341)
                                value_343 = _Cell(value_342)
                                _roots.operands[-1].append(value_343)
                                with _roots.heap.scope_context:
                                    try:
                                        value_344 = -(1.0)
                                        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_346 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("initMessageEvent", value_344, True, True, True, False, False, value_345, "MessageEvent.prototype.initMessageEvent", "", "")
                                        local_t2p_l8569_06b65a6fb8_346 = _roots.bind(_Cell(value_346))
                                    finally:
                                        _roots.heap.poll()
                                    value_348 = _roots.keep(local_t2p_l8569_06b65a6fb8_346)
                                    value_349 = _roots.keep(value_348)
                                value_350 = _Cell(value_349)
                                _roots.operands[-1].append(value_350)
                                with _roots.heap.scope_context:
                                    try:
                                        value_351 = "MessageEvent"
                                        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_351,))
                                        value_353 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 23.0, False, True, False, False, True, value_352, "", "", "")
                                        local_t2p_l8570_d899d3d216_353 = _roots.bind(_Cell(value_353))
                                    finally:
                                        _roots.heap.poll()
                                    value_355 = _roots.keep(local_t2p_l8570_d899d3d216_353)
                                    value_356 = _roots.keep(value_355)
                                value_357 = _Cell(value_356)
                                _roots.operands[-1].append(value_357)
                                value_358 = _roots.keep(_Vector([value_308, value_315, value_322, value_329, value_336, value_343, value_350, value_357], 8))
                                local_t2p_l8571_0ab84e22be_358 = _roots.bind(_Cell(value_358))
                            value_360 = _roots.keep(local_t2p_l8571_0ab84e22be_358)
                            value_361 = _roots.keep(value_360)
                        _roots.operands[0].append(value_361)
                        return value_361
                else:
                    pass
            with _roots.heap.statement_context:
                value_362 = local_t2p_l8520_639fde0238_0.get()
                value_363 = value_362 == "EventTarget"
                if value_363:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_364 = -(1.0)
                                        value_365 = 0.0
                                        value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_365,))
                                        value_367 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("length", value_364, False, True, False, False, True, value_366, "", "", "")
                                        local_t2p_l8572_12fd8b0181_367 = _roots.bind(_Cell(value_367))
                                    finally:
                                        _roots.heap.poll()
                                    value_369 = _roots.keep(local_t2p_l8572_12fd8b0181_367)
                                    value_370 = _roots.keep(value_369)
                                value_371 = _Cell(value_370)
                                _roots.operands[-1].append(value_371)
                                with _roots.heap.scope_context:
                                    try:
                                        value_372 = -(1.0)
                                        value_373 = "EventTarget"
                                        value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_373,))
                                        value_375 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("name", value_372, False, True, False, False, True, value_374, "", "", "")
                                        local_t2p_l8573_9f113afee8_375 = _roots.bind(_Cell(value_375))
                                    finally:
                                        _roots.heap.poll()
                                    value_377 = _roots.keep(local_t2p_l8573_9f113afee8_375)
                                    value_378 = _roots.keep(value_377)
                                value_379 = _Cell(value_378)
                                _roots.operands[-1].append(value_379)
                                with _roots.heap.scope_context:
                                    try:
                                        value_380 = -(1.0)
                                        value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_382 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("prototype", value_380, False, False, False, False, False, value_381, "", "", "")
                                        local_t2p_l8574_b7e8d0b0f3_382 = _roots.bind(_Cell(value_382))
                                    finally:
                                        _roots.heap.poll()
                                    value_384 = _roots.keep(local_t2p_l8574_b7e8d0b0f3_382)
                                    value_385 = _roots.keep(value_384)
                                value_386 = _Cell(value_385)
                                _roots.operands[-1].append(value_386)
                                with _roots.heap.scope_context:
                                    try:
                                        value_387 = True
                                        value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_387,))
                                        value_389 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 10.0, True, True, True, False, True, value_388, "", "", "")
                                        local_t2p_l8575_6549bf6a3b_389 = _roots.bind(_Cell(value_389))
                                    finally:
                                        _roots.heap.poll()
                                    value_391 = _roots.keep(local_t2p_l8575_6549bf6a3b_389)
                                    value_392 = _roots.keep(value_391)
                                value_393 = _Cell(value_392)
                                _roots.operands[-1].append(value_393)
                                value_394 = _roots.keep(_Vector([value_371, value_379, value_386, value_393], 4))
                                local_t2p_l8576_2e15d309eb_394 = _roots.bind(_Cell(value_394))
                            value_396 = _roots.keep(local_t2p_l8576_2e15d309eb_394)
                            value_397 = _roots.keep(value_396)
                        _roots.operands[0].append(value_397)
                        return value_397
                else:
                    pass
            with _roots.heap.statement_context:
                value_398 = local_t2p_l8520_639fde0238_0.get()
                value_399 = value_398 == "EventTarget.prototype"
                if value_399:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_400 = -(1.0)
                                        value_401 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_402 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("constructor", value_400, False, True, True, False, False, value_401, "EventTarget.prototype.constructor", "", "")
                                        local_t2p_l8577_86896d1c9b_402 = _roots.bind(_Cell(value_402))
                                    finally:
                                        _roots.heap.poll()
                                    value_404 = _roots.keep(local_t2p_l8577_86896d1c9b_402)
                                    value_405 = _roots.keep(value_404)
                                value_406 = _Cell(value_405)
                                _roots.operands[-1].append(value_406)
                                with _roots.heap.scope_context:
                                    try:
                                        value_407 = -(1.0)
                                        value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_409 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("addEventListener", value_407, True, True, True, False, False, value_408, "EventTarget.prototype.addEventListener", "", "")
                                        local_t2p_l8578_1d4b41ec78_409 = _roots.bind(_Cell(value_409))
                                    finally:
                                        _roots.heap.poll()
                                    value_411 = _roots.keep(local_t2p_l8578_1d4b41ec78_409)
                                    value_412 = _roots.keep(value_411)
                                value_413 = _Cell(value_412)
                                _roots.operands[-1].append(value_413)
                                with _roots.heap.scope_context:
                                    try:
                                        value_414 = -(1.0)
                                        value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_416 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("removeEventListener", value_414, True, True, True, False, False, value_415, "EventTarget.prototype.removeEventListener", "", "")
                                        local_t2p_l8579_de76df8132_416 = _roots.bind(_Cell(value_416))
                                    finally:
                                        _roots.heap.poll()
                                    value_418 = _roots.keep(local_t2p_l8579_de76df8132_416)
                                    value_419 = _roots.keep(value_418)
                                value_420 = _Cell(value_419)
                                _roots.operands[-1].append(value_420)
                                with _roots.heap.scope_context:
                                    try:
                                        value_421 = -(1.0)
                                        value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_423 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("dispatchEvent", value_421, True, True, True, False, False, value_422, "EventTarget.prototype.dispatchEvent", "", "")
                                        local_t2p_l8580_659ca0e88f_423 = _roots.bind(_Cell(value_423))
                                    finally:
                                        _roots.heap.poll()
                                    value_425 = _roots.keep(local_t2p_l8580_659ca0e88f_423)
                                    value_426 = _roots.keep(value_425)
                                value_427 = _Cell(value_426)
                                _roots.operands[-1].append(value_427)
                                with _roots.heap.scope_context:
                                    try:
                                        value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_429 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 6.0, False, True, True, False, False, value_428, "EventTarget.prototype.kNewListener", "", "")
                                        local_t2p_l8581_604b42e346_429 = _roots.bind(_Cell(value_429))
                                    finally:
                                        _roots.heap.poll()
                                    value_431 = _roots.keep(local_t2p_l8581_604b42e346_429)
                                    value_432 = _roots.keep(value_431)
                                value_433 = _Cell(value_432)
                                _roots.operands[-1].append(value_433)
                                with _roots.heap.scope_context:
                                    try:
                                        value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_435 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 7.0, False, True, True, False, False, value_434, "EventTarget.prototype.kRemoveListener", "", "")
                                        local_t2p_l8582_5842b41c45_435 = _roots.bind(_Cell(value_435))
                                    finally:
                                        _roots.heap.poll()
                                    value_437 = _roots.keep(local_t2p_l8582_5842b41c45_435)
                                    value_438 = _roots.keep(value_437)
                                value_439 = _Cell(value_438)
                                _roots.operands[-1].append(value_439)
                                with _roots.heap.scope_context:
                                    try:
                                        value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_441 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 24.0, False, True, True, False, False, value_440, "EventTarget.prototype.kRemoveWeakListenerHelper", "", "")
                                        local_t2p_l8583_999922dea6_441 = _roots.bind(_Cell(value_441))
                                    finally:
                                        _roots.heap.poll()
                                    value_443 = _roots.keep(local_t2p_l8583_999922dea6_441)
                                    value_444 = _roots.keep(value_443)
                                value_445 = _Cell(value_444)
                                _roots.operands[-1].append(value_445)
                                with _roots.heap.scope_context:
                                    try:
                                        value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_447 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 8.0, False, True, True, False, False, value_446, "EventTarget.prototype.nodejs.internal.kHybridDispatch", "", "")
                                        local_t2p_l8584_a19a86a1b9_447 = _roots.bind(_Cell(value_447))
                                    finally:
                                        _roots.heap.poll()
                                    value_449 = _roots.keep(local_t2p_l8584_a19a86a1b9_447)
                                    value_450 = _roots.keep(value_449)
                                value_451 = _Cell(value_450)
                                _roots.operands[-1].append(value_451)
                                with _roots.heap.scope_context:
                                    try:
                                        value_452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_453 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 9.0, False, True, True, False, False, value_452, "EventTarget.prototype.kCreateEvent", "", "")
                                        local_t2p_l8585_d37e97d9f9_453 = _roots.bind(_Cell(value_453))
                                    finally:
                                        _roots.heap.poll()
                                    value_455 = _roots.keep(local_t2p_l8585_d37e97d9f9_453)
                                    value_456 = _roots.keep(value_455)
                                value_457 = _Cell(value_456)
                                _roots.operands[-1].append(value_457)
                                with _roots.heap.scope_context:
                                    try:
                                        value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_459 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 22.0, False, True, True, False, False, value_458, "EventTarget.prototype.nodejs.util.inspect.custom", "", "")
                                        local_t2p_l8586_a7e12d099b_459 = _roots.bind(_Cell(value_459))
                                    finally:
                                        _roots.heap.poll()
                                    value_461 = _roots.keep(local_t2p_l8586_a7e12d099b_459)
                                    value_462 = _roots.keep(value_461)
                                value_463 = _Cell(value_462)
                                _roots.operands[-1].append(value_463)
                                with _roots.heap.scope_context:
                                    try:
                                        value_464 = "EventTarget"
                                        value_465 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_464,))
                                        value_466 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 23.0, False, True, False, False, True, value_465, "", "", "")
                                        local_t2p_l8587_17c6ce4f2d_466 = _roots.bind(_Cell(value_466))
                                    finally:
                                        _roots.heap.poll()
                                    value_468 = _roots.keep(local_t2p_l8587_17c6ce4f2d_466)
                                    value_469 = _roots.keep(value_468)
                                value_470 = _Cell(value_469)
                                _roots.operands[-1].append(value_470)
                                value_471 = _roots.keep(_Vector([value_406, value_413, value_420, value_427, value_433, value_439, value_445, value_451, value_457, value_463, value_470], 11))
                                local_t2p_l8588_590c5f3718_471 = _roots.bind(_Cell(value_471))
                            value_473 = _roots.keep(local_t2p_l8588_590c5f3718_471)
                            value_474 = _roots.keep(value_473)
                        _roots.operands[0].append(value_474)
                        return value_474
                else:
                    pass
            with _roots.heap.statement_context:
                value_475 = local_t2p_l8520_639fde0238_0.get()
                value_476 = value_475 == "EventTarget.instance"
                if value_476:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_477 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_478 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 12.0, True, True, True, False, False, value_477, "", "", "")
                                        local_t2p_l8589_efd4db9ce9_478 = _roots.bind(_Cell(value_478))
                                    finally:
                                        _roots.heap.poll()
                                    value_480 = _roots.keep(local_t2p_l8589_efd4db9ce9_478)
                                    value_481 = _roots.keep(value_480)
                                value_482 = _Cell(value_481)
                                _roots.operands[-1].append(value_482)
                                with _roots.heap.scope_context:
                                    try:
                                        value_483 = 10.0
                                        value_484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_483,))
                                        value_485 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 14.0, True, True, True, False, True, value_484, "", "", "")
                                        local_t2p_l8590_671a70363e_485 = _roots.bind(_Cell(value_485))
                                    finally:
                                        _roots.heap.poll()
                                    value_487 = _roots.keep(local_t2p_l8590_671a70363e_485)
                                    value_488 = _roots.keep(value_487)
                                value_489 = _Cell(value_488)
                                _roots.operands[-1].append(value_489)
                                with _roots.heap.scope_context:
                                    try:
                                        value_490 = False
                                        value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_490,))
                                        value_492 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 15.0, True, True, True, False, True, value_491, "", "", "")
                                        local_t2p_l8591_0a9367f38b_492 = _roots.bind(_Cell(value_492))
                                    finally:
                                        _roots.heap.poll()
                                    value_494 = _roots.keep(local_t2p_l8591_0a9367f38b_492)
                                    value_495 = _roots.keep(value_494)
                                value_496 = _Cell(value_495)
                                _roots.operands[-1].append(value_496)
                                with _roots.heap.scope_context:
                                    try:
                                        value_497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_498 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 13.0, True, True, True, False, False, value_497, "", "", "")
                                        local_t2p_l8592_c9829fc51c_498 = _roots.bind(_Cell(value_498))
                                    finally:
                                        _roots.heap.poll()
                                    value_500 = _roots.keep(local_t2p_l8592_c9829fc51c_498)
                                    value_501 = _roots.keep(value_500)
                                value_502 = _Cell(value_501)
                                _roots.operands[-1].append(value_502)
                                value_503 = _roots.keep(_Vector([value_482, value_489, value_496, value_502], 4))
                                local_t2p_l8593_722dd50c6f_503 = _roots.bind(_Cell(value_503))
                            value_505 = _roots.keep(local_t2p_l8593_722dd50c6f_503)
                            value_506 = _roots.keep(value_505)
                        _roots.operands[0].append(value_506)
                        return value_506
                else:
                    pass
            with _roots.heap.statement_context:
                value_507 = local_t2p_l8520_639fde0238_0.get()
                value_508 = value_507 == "NodeEventTarget"
                if value_508:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_509 = -(1.0)
                                        value_510 = 0.0
                                        value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_510,))
                                        value_512 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("length", value_509, False, True, False, False, True, value_511, "", "", "")
                                        local_t2p_l8594_f3fa0df035_512 = _roots.bind(_Cell(value_512))
                                    finally:
                                        _roots.heap.poll()
                                    value_514 = _roots.keep(local_t2p_l8594_f3fa0df035_512)
                                    value_515 = _roots.keep(value_514)
                                value_516 = _Cell(value_515)
                                _roots.operands[-1].append(value_516)
                                with _roots.heap.scope_context:
                                    try:
                                        value_517 = -(1.0)
                                        value_518 = "NodeEventTarget"
                                        value_519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_518,))
                                        value_520 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("name", value_517, False, True, False, False, True, value_519, "", "", "")
                                        local_t2p_l8595_4b52bb4793_520 = _roots.bind(_Cell(value_520))
                                    finally:
                                        _roots.heap.poll()
                                    value_522 = _roots.keep(local_t2p_l8595_4b52bb4793_520)
                                    value_523 = _roots.keep(value_522)
                                value_524 = _Cell(value_523)
                                _roots.operands[-1].append(value_524)
                                with _roots.heap.scope_context:
                                    try:
                                        value_525 = -(1.0)
                                        value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_527 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("prototype", value_525, False, False, False, False, False, value_526, "", "", "")
                                        local_t2p_l8596_cd1d3b9712_527 = _roots.bind(_Cell(value_527))
                                    finally:
                                        _roots.heap.poll()
                                    value_529 = _roots.keep(local_t2p_l8596_cd1d3b9712_527)
                                    value_530 = _roots.keep(value_529)
                                value_531 = _Cell(value_530)
                                _roots.operands[-1].append(value_531)
                                with _roots.heap.scope_context:
                                    try:
                                        value_532 = -(1.0)
                                        value_533 = 10.0
                                        value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_533,))
                                        value_535 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("defaultMaxListeners", value_532, True, True, True, False, True, value_534, "", "", "")
                                        local_t2p_l8597_7beea31613_535 = _roots.bind(_Cell(value_535))
                                    finally:
                                        _roots.heap.poll()
                                    value_537 = _roots.keep(local_t2p_l8597_7beea31613_535)
                                    value_538 = _roots.keep(value_537)
                                value_539 = _Cell(value_538)
                                _roots.operands[-1].append(value_539)
                                with _roots.heap.scope_context:
                                    try:
                                        value_540 = True
                                        value_541 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_540,))
                                        value_542 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 11.0, True, True, True, False, True, value_541, "", "", "")
                                        local_t2p_l8598_50942bc0ab_542 = _roots.bind(_Cell(value_542))
                                    finally:
                                        _roots.heap.poll()
                                    value_544 = _roots.keep(local_t2p_l8598_50942bc0ab_542)
                                    value_545 = _roots.keep(value_544)
                                value_546 = _Cell(value_545)
                                _roots.operands[-1].append(value_546)
                                value_547 = _roots.keep(_Vector([value_516, value_524, value_531, value_539, value_546], 5))
                                local_t2p_l8599_0e7c350dc1_547 = _roots.bind(_Cell(value_547))
                            value_549 = _roots.keep(local_t2p_l8599_0e7c350dc1_547)
                            value_550 = _roots.keep(value_549)
                        _roots.operands[0].append(value_550)
                        return value_550
                else:
                    pass
            with _roots.heap.statement_context:
                value_551 = local_t2p_l8520_639fde0238_0.get()
                value_552 = value_551 == "NodeEventTarget.prototype"
                if value_552:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_553 = -(1.0)
                                        value_554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_555 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("constructor", value_553, False, True, True, False, False, value_554, "NodeEventTarget.prototype.constructor", "", "")
                                        local_t2p_l8600_2705775799_555 = _roots.bind(_Cell(value_555))
                                    finally:
                                        _roots.heap.poll()
                                    value_557 = _roots.keep(local_t2p_l8600_2705775799_555)
                                    value_558 = _roots.keep(value_557)
                                value_559 = _Cell(value_558)
                                _roots.operands[-1].append(value_559)
                                with _roots.heap.scope_context:
                                    try:
                                        value_560 = -(1.0)
                                        value_561 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_562 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("setMaxListeners", value_560, True, True, True, False, False, value_561, "NodeEventTarget.prototype.setMaxListeners", "", "")
                                        local_t2p_l8601_aeaba8c553_562 = _roots.bind(_Cell(value_562))
                                    finally:
                                        _roots.heap.poll()
                                    value_564 = _roots.keep(local_t2p_l8601_aeaba8c553_562)
                                    value_565 = _roots.keep(value_564)
                                value_566 = _Cell(value_565)
                                _roots.operands[-1].append(value_566)
                                with _roots.heap.scope_context:
                                    try:
                                        value_567 = -(1.0)
                                        value_568 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_569 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("getMaxListeners", value_567, True, True, True, False, False, value_568, "NodeEventTarget.prototype.getMaxListeners", "", "")
                                        local_t2p_l8602_b812d9f4b6_569 = _roots.bind(_Cell(value_569))
                                    finally:
                                        _roots.heap.poll()
                                    value_571 = _roots.keep(local_t2p_l8602_b812d9f4b6_569)
                                    value_572 = _roots.keep(value_571)
                                value_573 = _Cell(value_572)
                                _roots.operands[-1].append(value_573)
                                with _roots.heap.scope_context:
                                    try:
                                        value_574 = -(1.0)
                                        value_575 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_576 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("eventNames", value_574, True, True, True, False, False, value_575, "NodeEventTarget.prototype.eventNames", "", "")
                                        local_t2p_l8603_07b42b8967_576 = _roots.bind(_Cell(value_576))
                                    finally:
                                        _roots.heap.poll()
                                    value_578 = _roots.keep(local_t2p_l8603_07b42b8967_576)
                                    value_579 = _roots.keep(value_578)
                                value_580 = _Cell(value_579)
                                _roots.operands[-1].append(value_580)
                                with _roots.heap.scope_context:
                                    try:
                                        value_581 = -(1.0)
                                        value_582 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_583 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("listenerCount", value_581, True, True, True, False, False, value_582, "NodeEventTarget.prototype.listenerCount", "", "")
                                        local_t2p_l8604_bbbbe4e6c2_583 = _roots.bind(_Cell(value_583))
                                    finally:
                                        _roots.heap.poll()
                                    value_585 = _roots.keep(local_t2p_l8604_bbbbe4e6c2_583)
                                    value_586 = _roots.keep(value_585)
                                value_587 = _Cell(value_586)
                                _roots.operands[-1].append(value_587)
                                with _roots.heap.scope_context:
                                    try:
                                        value_588 = -(1.0)
                                        value_589 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_590 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("off", value_588, True, True, True, False, False, value_589, "NodeEventTarget.prototype.off", "", "")
                                        local_t2p_l8605_598ca5754c_590 = _roots.bind(_Cell(value_590))
                                    finally:
                                        _roots.heap.poll()
                                    value_592 = _roots.keep(local_t2p_l8605_598ca5754c_590)
                                    value_593 = _roots.keep(value_592)
                                value_594 = _Cell(value_593)
                                _roots.operands[-1].append(value_594)
                                with _roots.heap.scope_context:
                                    try:
                                        value_595 = -(1.0)
                                        value_596 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_597 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("removeListener", value_595, True, True, True, False, False, value_596, "NodeEventTarget.prototype.removeListener", "", "")
                                        local_t2p_l8606_2a0622d9ae_597 = _roots.bind(_Cell(value_597))
                                    finally:
                                        _roots.heap.poll()
                                    value_599 = _roots.keep(local_t2p_l8606_2a0622d9ae_597)
                                    value_600 = _roots.keep(value_599)
                                value_601 = _Cell(value_600)
                                _roots.operands[-1].append(value_601)
                                with _roots.heap.scope_context:
                                    try:
                                        value_602 = -(1.0)
                                        value_603 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_604 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("on", value_602, True, True, True, False, False, value_603, "NodeEventTarget.prototype.on", "", "")
                                        local_t2p_l8607_e7146f531e_604 = _roots.bind(_Cell(value_604))
                                    finally:
                                        _roots.heap.poll()
                                    value_606 = _roots.keep(local_t2p_l8607_e7146f531e_604)
                                    value_607 = _roots.keep(value_606)
                                value_608 = _Cell(value_607)
                                _roots.operands[-1].append(value_608)
                                with _roots.heap.scope_context:
                                    try:
                                        value_609 = -(1.0)
                                        value_610 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_611 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("addListener", value_609, True, True, True, False, False, value_610, "NodeEventTarget.prototype.addListener", "", "")
                                        local_t2p_l8608_acc1a7761a_611 = _roots.bind(_Cell(value_611))
                                    finally:
                                        _roots.heap.poll()
                                    value_613 = _roots.keep(local_t2p_l8608_acc1a7761a_611)
                                    value_614 = _roots.keep(value_613)
                                value_615 = _Cell(value_614)
                                _roots.operands[-1].append(value_615)
                                with _roots.heap.scope_context:
                                    try:
                                        value_616 = -(1.0)
                                        value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_618 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("emit", value_616, True, True, True, False, False, value_617, "NodeEventTarget.prototype.emit", "", "")
                                        local_t2p_l8609_310ccc9566_618 = _roots.bind(_Cell(value_618))
                                    finally:
                                        _roots.heap.poll()
                                    value_620 = _roots.keep(local_t2p_l8609_310ccc9566_618)
                                    value_621 = _roots.keep(value_620)
                                value_622 = _Cell(value_621)
                                _roots.operands[-1].append(value_622)
                                with _roots.heap.scope_context:
                                    try:
                                        value_623 = -(1.0)
                                        value_624 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_625 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("once", value_623, True, True, True, False, False, value_624, "NodeEventTarget.prototype.once", "", "")
                                        local_t2p_l8610_b7893e5c1a_625 = _roots.bind(_Cell(value_625))
                                    finally:
                                        _roots.heap.poll()
                                    value_627 = _roots.keep(local_t2p_l8610_b7893e5c1a_625)
                                    value_628 = _roots.keep(value_627)
                                value_629 = _Cell(value_628)
                                _roots.operands[-1].append(value_629)
                                with _roots.heap.scope_context:
                                    try:
                                        value_630 = -(1.0)
                                        value_631 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_632 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("removeAllListeners", value_630, True, True, True, False, False, value_631, "NodeEventTarget.prototype.removeAllListeners", "", "")
                                        local_t2p_l8611_50aa1e1add_632 = _roots.bind(_Cell(value_632))
                                    finally:
                                        _roots.heap.poll()
                                    value_634 = _roots.keep(local_t2p_l8611_50aa1e1add_632)
                                    value_635 = _roots.keep(value_634)
                                value_636 = _Cell(value_635)
                                _roots.operands[-1].append(value_636)
                                value_637 = _roots.keep(_Vector([value_559, value_566, value_573, value_580, value_587, value_594, value_601, value_608, value_615, value_622, value_629, value_636], 12))
                                local_t2p_l8612_ab593e226e_637 = _roots.bind(_Cell(value_637))
                            value_639 = _roots.keep(local_t2p_l8612_ab593e226e_637)
                            value_640 = _roots.keep(value_639)
                        _roots.operands[0].append(value_640)
                        return value_640
                else:
                    pass
            with _roots.heap.statement_context:
                value_641 = local_t2p_l8520_639fde0238_0.get()
                value_642 = value_641 == "NodeEventTarget.instance"
                if value_642:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_643 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_644 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 12.0, True, True, True, False, False, value_643, "", "", "")
                                        local_t2p_l8613_3664b9b871_644 = _roots.bind(_Cell(value_644))
                                    finally:
                                        _roots.heap.poll()
                                    value_646 = _roots.keep(local_t2p_l8613_3664b9b871_644)
                                    value_647 = _roots.keep(value_646)
                                value_648 = _Cell(value_647)
                                _roots.operands[-1].append(value_648)
                                with _roots.heap.scope_context:
                                    try:
                                        value_649 = 10.0
                                        value_650 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_649,))
                                        value_651 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 14.0, True, True, True, False, True, value_650, "", "", "")
                                        local_t2p_l8614_857ab81bfc_651 = _roots.bind(_Cell(value_651))
                                    finally:
                                        _roots.heap.poll()
                                    value_653 = _roots.keep(local_t2p_l8614_857ab81bfc_651)
                                    value_654 = _roots.keep(value_653)
                                value_655 = _Cell(value_654)
                                _roots.operands[-1].append(value_655)
                                with _roots.heap.scope_context:
                                    try:
                                        value_656 = False
                                        value_657 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_656,))
                                        value_658 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 15.0, True, True, True, False, True, value_657, "", "", "")
                                        local_t2p_l8615_e94ec1e256_658 = _roots.bind(_Cell(value_658))
                                    finally:
                                        _roots.heap.poll()
                                    value_660 = _roots.keep(local_t2p_l8615_e94ec1e256_658)
                                    value_661 = _roots.keep(value_660)
                                value_662 = _Cell(value_661)
                                _roots.operands[-1].append(value_662)
                                with _roots.heap.scope_context:
                                    try:
                                        value_663 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_664 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 13.0, True, True, True, False, False, value_663, "", "", "")
                                        local_t2p_l8616_967b04207c_664 = _roots.bind(_Cell(value_664))
                                    finally:
                                        _roots.heap.poll()
                                    value_666 = _roots.keep(local_t2p_l8616_967b04207c_664)
                                    value_667 = _roots.keep(value_666)
                                value_668 = _Cell(value_667)
                                _roots.operands[-1].append(value_668)
                                value_669 = _roots.keep(_Vector([value_648, value_655, value_662, value_668], 4))
                                local_t2p_l8617_345af1563e_669 = _roots.bind(_Cell(value_669))
                            value_671 = _roots.keep(local_t2p_l8617_345af1563e_669)
                            value_672 = _roots.keep(value_671)
                        _roots.operands[0].append(value_672)
                        return value_672
                else:
                    pass
            with _roots.heap.statement_context:
                value_673 = local_t2p_l8520_639fde0238_0.get()
                value_674 = value_673 == "DOMException"
                if value_674:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_675 = -(1.0)
                                        value_676 = 0.0
                                        value_677 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_676,))
                                        value_678 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("length", value_675, False, True, False, False, True, value_677, "", "", "")
                                        local_t2p_l8618_478cf65178_678 = _roots.bind(_Cell(value_678))
                                    finally:
                                        _roots.heap.poll()
                                    value_680 = _roots.keep(local_t2p_l8618_478cf65178_678)
                                    value_681 = _roots.keep(value_680)
                                value_682 = _Cell(value_681)
                                _roots.operands[-1].append(value_682)
                                with _roots.heap.scope_context:
                                    try:
                                        value_683 = -(1.0)
                                        value_684 = "DOMException"
                                        value_685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_684,))
                                        value_686 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("name", value_683, False, True, False, False, True, value_685, "", "", "")
                                        local_t2p_l8619_9f47fcd369_686 = _roots.bind(_Cell(value_686))
                                    finally:
                                        _roots.heap.poll()
                                    value_688 = _roots.keep(local_t2p_l8619_9f47fcd369_686)
                                    value_689 = _roots.keep(value_688)
                                value_690 = _Cell(value_689)
                                _roots.operands[-1].append(value_690)
                                with _roots.heap.scope_context:
                                    try:
                                        value_691 = -(1.0)
                                        value_692 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_693 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("prototype", value_691, False, False, False, False, False, value_692, "", "", "")
                                        local_t2p_l8620_e5fba595f6_693 = _roots.bind(_Cell(value_693))
                                    finally:
                                        _roots.heap.poll()
                                    value_695 = _roots.keep(local_t2p_l8620_e5fba595f6_693)
                                    value_696 = _roots.keep(value_695)
                                value_697 = _Cell(value_696)
                                _roots.operands[-1].append(value_697)
                                with _roots.heap.scope_context:
                                    try:
                                        value_698 = -(1.0)
                                        value_699 = 1.0
                                        value_700 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_699,))
                                        value_701 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INDEX_SIZE_ERR", value_698, True, False, False, False, True, value_700, "", "", "")
                                        local_t2p_l8621_2894b8b29b_701 = _roots.bind(_Cell(value_701))
                                    finally:
                                        _roots.heap.poll()
                                    value_703 = _roots.keep(local_t2p_l8621_2894b8b29b_701)
                                    value_704 = _roots.keep(value_703)
                                value_705 = _Cell(value_704)
                                _roots.operands[-1].append(value_705)
                                with _roots.heap.scope_context:
                                    try:
                                        value_706 = -(1.0)
                                        value_707 = 2.0
                                        value_708 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_707,))
                                        value_709 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("DOMSTRING_SIZE_ERR", value_706, True, False, False, False, True, value_708, "", "", "")
                                        local_t2p_l8622_e596aa31d5_709 = _roots.bind(_Cell(value_709))
                                    finally:
                                        _roots.heap.poll()
                                    value_711 = _roots.keep(local_t2p_l8622_e596aa31d5_709)
                                    value_712 = _roots.keep(value_711)
                                value_713 = _Cell(value_712)
                                _roots.operands[-1].append(value_713)
                                with _roots.heap.scope_context:
                                    try:
                                        value_714 = -(1.0)
                                        value_715 = 3.0
                                        value_716 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_715,))
                                        value_717 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("HIERARCHY_REQUEST_ERR", value_714, True, False, False, False, True, value_716, "", "", "")
                                        local_t2p_l8623_461e579cb8_717 = _roots.bind(_Cell(value_717))
                                    finally:
                                        _roots.heap.poll()
                                    value_719 = _roots.keep(local_t2p_l8623_461e579cb8_717)
                                    value_720 = _roots.keep(value_719)
                                value_721 = _Cell(value_720)
                                _roots.operands[-1].append(value_721)
                                with _roots.heap.scope_context:
                                    try:
                                        value_722 = -(1.0)
                                        value_723 = 4.0
                                        value_724 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_723,))
                                        value_725 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("WRONG_DOCUMENT_ERR", value_722, True, False, False, False, True, value_724, "", "", "")
                                        local_t2p_l8624_abf264628c_725 = _roots.bind(_Cell(value_725))
                                    finally:
                                        _roots.heap.poll()
                                    value_727 = _roots.keep(local_t2p_l8624_abf264628c_725)
                                    value_728 = _roots.keep(value_727)
                                value_729 = _Cell(value_728)
                                _roots.operands[-1].append(value_729)
                                with _roots.heap.scope_context:
                                    try:
                                        value_730 = -(1.0)
                                        value_731 = 5.0
                                        value_732 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_731,))
                                        value_733 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INVALID_CHARACTER_ERR", value_730, True, False, False, False, True, value_732, "", "", "")
                                        local_t2p_l8625_1325f282c7_733 = _roots.bind(_Cell(value_733))
                                    finally:
                                        _roots.heap.poll()
                                    value_735 = _roots.keep(local_t2p_l8625_1325f282c7_733)
                                    value_736 = _roots.keep(value_735)
                                value_737 = _Cell(value_736)
                                _roots.operands[-1].append(value_737)
                                with _roots.heap.scope_context:
                                    try:
                                        value_738 = -(1.0)
                                        value_739 = 6.0
                                        value_740 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_739,))
                                        value_741 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NO_DATA_ALLOWED_ERR", value_738, True, False, False, False, True, value_740, "", "", "")
                                        local_t2p_l8626_126d94edf4_741 = _roots.bind(_Cell(value_741))
                                    finally:
                                        _roots.heap.poll()
                                    value_743 = _roots.keep(local_t2p_l8626_126d94edf4_741)
                                    value_744 = _roots.keep(value_743)
                                value_745 = _Cell(value_744)
                                _roots.operands[-1].append(value_745)
                                with _roots.heap.scope_context:
                                    try:
                                        value_746 = -(1.0)
                                        value_747 = 7.0
                                        value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_747,))
                                        value_749 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NO_MODIFICATION_ALLOWED_ERR", value_746, True, False, False, False, True, value_748, "", "", "")
                                        local_t2p_l8627_f07cd078aa_749 = _roots.bind(_Cell(value_749))
                                    finally:
                                        _roots.heap.poll()
                                    value_751 = _roots.keep(local_t2p_l8627_f07cd078aa_749)
                                    value_752 = _roots.keep(value_751)
                                value_753 = _Cell(value_752)
                                _roots.operands[-1].append(value_753)
                                with _roots.heap.scope_context:
                                    try:
                                        value_754 = -(1.0)
                                        value_755 = 8.0
                                        value_756 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_755,))
                                        value_757 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NOT_FOUND_ERR", value_754, True, False, False, False, True, value_756, "", "", "")
                                        local_t2p_l8628_831951d6e7_757 = _roots.bind(_Cell(value_757))
                                    finally:
                                        _roots.heap.poll()
                                    value_759 = _roots.keep(local_t2p_l8628_831951d6e7_757)
                                    value_760 = _roots.keep(value_759)
                                value_761 = _Cell(value_760)
                                _roots.operands[-1].append(value_761)
                                with _roots.heap.scope_context:
                                    try:
                                        value_762 = -(1.0)
                                        value_763 = 9.0
                                        value_764 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_763,))
                                        value_765 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NOT_SUPPORTED_ERR", value_762, True, False, False, False, True, value_764, "", "", "")
                                        local_t2p_l8629_eabf8d41a2_765 = _roots.bind(_Cell(value_765))
                                    finally:
                                        _roots.heap.poll()
                                    value_767 = _roots.keep(local_t2p_l8629_eabf8d41a2_765)
                                    value_768 = _roots.keep(value_767)
                                value_769 = _Cell(value_768)
                                _roots.operands[-1].append(value_769)
                                with _roots.heap.scope_context:
                                    try:
                                        value_770 = -(1.0)
                                        value_771 = 10.0
                                        value_772 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_771,))
                                        value_773 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INUSE_ATTRIBUTE_ERR", value_770, True, False, False, False, True, value_772, "", "", "")
                                        local_t2p_l8630_57ee572d5d_773 = _roots.bind(_Cell(value_773))
                                    finally:
                                        _roots.heap.poll()
                                    value_775 = _roots.keep(local_t2p_l8630_57ee572d5d_773)
                                    value_776 = _roots.keep(value_775)
                                value_777 = _Cell(value_776)
                                _roots.operands[-1].append(value_777)
                                with _roots.heap.scope_context:
                                    try:
                                        value_778 = -(1.0)
                                        value_779 = 11.0
                                        value_780 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_779,))
                                        value_781 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INVALID_STATE_ERR", value_778, True, False, False, False, True, value_780, "", "", "")
                                        local_t2p_l8631_9199f19d48_781 = _roots.bind(_Cell(value_781))
                                    finally:
                                        _roots.heap.poll()
                                    value_783 = _roots.keep(local_t2p_l8631_9199f19d48_781)
                                    value_784 = _roots.keep(value_783)
                                value_785 = _Cell(value_784)
                                _roots.operands[-1].append(value_785)
                                with _roots.heap.scope_context:
                                    try:
                                        value_786 = -(1.0)
                                        value_787 = 12.0
                                        value_788 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_787,))
                                        value_789 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("SYNTAX_ERR", value_786, True, False, False, False, True, value_788, "", "", "")
                                        local_t2p_l8632_0d63e6efae_789 = _roots.bind(_Cell(value_789))
                                    finally:
                                        _roots.heap.poll()
                                    value_791 = _roots.keep(local_t2p_l8632_0d63e6efae_789)
                                    value_792 = _roots.keep(value_791)
                                value_793 = _Cell(value_792)
                                _roots.operands[-1].append(value_793)
                                with _roots.heap.scope_context:
                                    try:
                                        value_794 = -(1.0)
                                        value_795 = 13.0
                                        value_796 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_795,))
                                        value_797 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INVALID_MODIFICATION_ERR", value_794, True, False, False, False, True, value_796, "", "", "")
                                        local_t2p_l8633_e67dc1a339_797 = _roots.bind(_Cell(value_797))
                                    finally:
                                        _roots.heap.poll()
                                    value_799 = _roots.keep(local_t2p_l8633_e67dc1a339_797)
                                    value_800 = _roots.keep(value_799)
                                value_801 = _Cell(value_800)
                                _roots.operands[-1].append(value_801)
                                with _roots.heap.scope_context:
                                    try:
                                        value_802 = -(1.0)
                                        value_803 = 14.0
                                        value_804 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_803,))
                                        value_805 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NAMESPACE_ERR", value_802, True, False, False, False, True, value_804, "", "", "")
                                        local_t2p_l8634_28db50ddbc_805 = _roots.bind(_Cell(value_805))
                                    finally:
                                        _roots.heap.poll()
                                    value_807 = _roots.keep(local_t2p_l8634_28db50ddbc_805)
                                    value_808 = _roots.keep(value_807)
                                value_809 = _Cell(value_808)
                                _roots.operands[-1].append(value_809)
                                with _roots.heap.scope_context:
                                    try:
                                        value_810 = -(1.0)
                                        value_811 = 15.0
                                        value_812 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_811,))
                                        value_813 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INVALID_ACCESS_ERR", value_810, True, False, False, False, True, value_812, "", "", "")
                                        local_t2p_l8635_1052460f9e_813 = _roots.bind(_Cell(value_813))
                                    finally:
                                        _roots.heap.poll()
                                    value_815 = _roots.keep(local_t2p_l8635_1052460f9e_813)
                                    value_816 = _roots.keep(value_815)
                                value_817 = _Cell(value_816)
                                _roots.operands[-1].append(value_817)
                                with _roots.heap.scope_context:
                                    try:
                                        value_818 = -(1.0)
                                        value_819 = 16.0
                                        value_820 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_819,))
                                        value_821 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("VALIDATION_ERR", value_818, True, False, False, False, True, value_820, "", "", "")
                                        local_t2p_l8636_ed6313f59d_821 = _roots.bind(_Cell(value_821))
                                    finally:
                                        _roots.heap.poll()
                                    value_823 = _roots.keep(local_t2p_l8636_ed6313f59d_821)
                                    value_824 = _roots.keep(value_823)
                                value_825 = _Cell(value_824)
                                _roots.operands[-1].append(value_825)
                                with _roots.heap.scope_context:
                                    try:
                                        value_826 = -(1.0)
                                        value_827 = 17.0
                                        value_828 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_827,))
                                        value_829 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("TYPE_MISMATCH_ERR", value_826, True, False, False, False, True, value_828, "", "", "")
                                        local_t2p_l8637_e0481b56c5_829 = _roots.bind(_Cell(value_829))
                                    finally:
                                        _roots.heap.poll()
                                    value_831 = _roots.keep(local_t2p_l8637_e0481b56c5_829)
                                    value_832 = _roots.keep(value_831)
                                value_833 = _Cell(value_832)
                                _roots.operands[-1].append(value_833)
                                with _roots.heap.scope_context:
                                    try:
                                        value_834 = -(1.0)
                                        value_835 = 18.0
                                        value_836 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_835,))
                                        value_837 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("SECURITY_ERR", value_834, True, False, False, False, True, value_836, "", "", "")
                                        local_t2p_l8638_858a3d1822_837 = _roots.bind(_Cell(value_837))
                                    finally:
                                        _roots.heap.poll()
                                    value_839 = _roots.keep(local_t2p_l8638_858a3d1822_837)
                                    value_840 = _roots.keep(value_839)
                                value_841 = _Cell(value_840)
                                _roots.operands[-1].append(value_841)
                                with _roots.heap.scope_context:
                                    try:
                                        value_842 = -(1.0)
                                        value_843 = 19.0
                                        value_844 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_843,))
                                        value_845 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NETWORK_ERR", value_842, True, False, False, False, True, value_844, "", "", "")
                                        local_t2p_l8639_fba00abb98_845 = _roots.bind(_Cell(value_845))
                                    finally:
                                        _roots.heap.poll()
                                    value_847 = _roots.keep(local_t2p_l8639_fba00abb98_845)
                                    value_848 = _roots.keep(value_847)
                                value_849 = _Cell(value_848)
                                _roots.operands[-1].append(value_849)
                                with _roots.heap.scope_context:
                                    try:
                                        value_850 = -(1.0)
                                        value_851 = 20.0
                                        value_852 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_851,))
                                        value_853 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("ABORT_ERR", value_850, True, False, False, False, True, value_852, "", "", "")
                                        local_t2p_l8640_334f518d0a_853 = _roots.bind(_Cell(value_853))
                                    finally:
                                        _roots.heap.poll()
                                    value_855 = _roots.keep(local_t2p_l8640_334f518d0a_853)
                                    value_856 = _roots.keep(value_855)
                                value_857 = _Cell(value_856)
                                _roots.operands[-1].append(value_857)
                                with _roots.heap.scope_context:
                                    try:
                                        value_858 = -(1.0)
                                        value_859 = 21.0
                                        value_860 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_859,))
                                        value_861 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("URL_MISMATCH_ERR", value_858, True, False, False, False, True, value_860, "", "", "")
                                        local_t2p_l8641_5aa673a22b_861 = _roots.bind(_Cell(value_861))
                                    finally:
                                        _roots.heap.poll()
                                    value_863 = _roots.keep(local_t2p_l8641_5aa673a22b_861)
                                    value_864 = _roots.keep(value_863)
                                value_865 = _Cell(value_864)
                                _roots.operands[-1].append(value_865)
                                with _roots.heap.scope_context:
                                    try:
                                        value_866 = -(1.0)
                                        value_867 = 22.0
                                        value_868 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_867,))
                                        value_869 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("QUOTA_EXCEEDED_ERR", value_866, True, False, False, False, True, value_868, "", "", "")
                                        local_t2p_l8642_b3d4558efc_869 = _roots.bind(_Cell(value_869))
                                    finally:
                                        _roots.heap.poll()
                                    value_871 = _roots.keep(local_t2p_l8642_b3d4558efc_869)
                                    value_872 = _roots.keep(value_871)
                                value_873 = _Cell(value_872)
                                _roots.operands[-1].append(value_873)
                                with _roots.heap.scope_context:
                                    try:
                                        value_874 = -(1.0)
                                        value_875 = 23.0
                                        value_876 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_875,))
                                        value_877 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("TIMEOUT_ERR", value_874, True, False, False, False, True, value_876, "", "", "")
                                        local_t2p_l8643_983826829c_877 = _roots.bind(_Cell(value_877))
                                    finally:
                                        _roots.heap.poll()
                                    value_879 = _roots.keep(local_t2p_l8643_983826829c_877)
                                    value_880 = _roots.keep(value_879)
                                value_881 = _Cell(value_880)
                                _roots.operands[-1].append(value_881)
                                with _roots.heap.scope_context:
                                    try:
                                        value_882 = -(1.0)
                                        value_883 = 24.0
                                        value_884 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_883,))
                                        value_885 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INVALID_NODE_TYPE_ERR", value_882, True, False, False, False, True, value_884, "", "", "")
                                        local_t2p_l8644_59ef5e9af8_885 = _roots.bind(_Cell(value_885))
                                    finally:
                                        _roots.heap.poll()
                                    value_887 = _roots.keep(local_t2p_l8644_59ef5e9af8_885)
                                    value_888 = _roots.keep(value_887)
                                value_889 = _Cell(value_888)
                                _roots.operands[-1].append(value_889)
                                with _roots.heap.scope_context:
                                    try:
                                        value_890 = -(1.0)
                                        value_891 = 25.0
                                        value_892 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_891,))
                                        value_893 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("DATA_CLONE_ERR", value_890, True, False, False, False, True, value_892, "", "", "")
                                        local_t2p_l8645_f47afd44ce_893 = _roots.bind(_Cell(value_893))
                                    finally:
                                        _roots.heap.poll()
                                    value_895 = _roots.keep(local_t2p_l8645_f47afd44ce_893)
                                    value_896 = _roots.keep(value_895)
                                value_897 = _Cell(value_896)
                                _roots.operands[-1].append(value_897)
                                value_898 = _roots.keep(_Vector([value_682, value_690, value_697, value_705, value_713, value_721, value_729, value_737, value_745, value_753, value_761, value_769, value_777, value_785, value_793, value_801, value_809, value_817, value_825, value_833, value_841, value_849, value_857, value_865, value_873, value_881, value_889, value_897], 28))
                                local_t2p_l8646_4dee4d9c8a_898 = _roots.bind(_Cell(value_898))
                            value_900 = _roots.keep(local_t2p_l8646_4dee4d9c8a_898)
                            value_901 = _roots.keep(value_900)
                        _roots.operands[0].append(value_901)
                        return value_901
                else:
                    pass
            with _roots.heap.statement_context:
                value_902 = local_t2p_l8520_639fde0238_0.get()
                value_903 = value_902 == "DOMException.prototype"
                if value_903:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_904 = -(1.0)
                                        value_905 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_906 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("constructor", value_904, False, True, True, False, False, value_905, "DOMException.prototype.constructor", "", "")
                                        local_t2p_l8647_b030f772c8_906 = _roots.bind(_Cell(value_906))
                                    finally:
                                        _roots.heap.poll()
                                    value_908 = _roots.keep(local_t2p_l8647_b030f772c8_906)
                                    value_909 = _roots.keep(value_908)
                                value_910 = _Cell(value_909)
                                _roots.operands[-1].append(value_910)
                                with _roots.heap.scope_context:
                                    try:
                                        value_911 = -(1.0)
                                        value_912 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_913 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("name", value_911, True, True, False, True, False, value_912, "", "DOMException.prototype.name:get", "")
                                        local_t2p_l8648_d5bf7e70ef_913 = _roots.bind(_Cell(value_913))
                                    finally:
                                        _roots.heap.poll()
                                    value_915 = _roots.keep(local_t2p_l8648_d5bf7e70ef_913)
                                    value_916 = _roots.keep(value_915)
                                value_917 = _Cell(value_916)
                                _roots.operands[-1].append(value_917)
                                with _roots.heap.scope_context:
                                    try:
                                        value_918 = -(1.0)
                                        value_919 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_920 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("message", value_918, True, True, False, True, False, value_919, "", "DOMException.prototype.message:get", "")
                                        local_t2p_l8649_123ceeed6f_920 = _roots.bind(_Cell(value_920))
                                    finally:
                                        _roots.heap.poll()
                                    value_922 = _roots.keep(local_t2p_l8649_123ceeed6f_920)
                                    value_923 = _roots.keep(value_922)
                                value_924 = _Cell(value_923)
                                _roots.operands[-1].append(value_924)
                                with _roots.heap.scope_context:
                                    try:
                                        value_925 = -(1.0)
                                        value_926 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_927 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("code", value_925, True, True, False, True, False, value_926, "", "DOMException.prototype.code:get", "")
                                        local_t2p_l8650_7821e915fb_927 = _roots.bind(_Cell(value_927))
                                    finally:
                                        _roots.heap.poll()
                                    value_929 = _roots.keep(local_t2p_l8650_7821e915fb_927)
                                    value_930 = _roots.keep(value_929)
                                value_931 = _Cell(value_930)
                                _roots.operands[-1].append(value_931)
                                with _roots.heap.scope_context:
                                    try:
                                        value_932 = -(1.0)
                                        value_933 = 1.0
                                        value_934 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_933,))
                                        value_935 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INDEX_SIZE_ERR", value_932, True, False, False, False, True, value_934, "", "", "")
                                        local_t2p_l8651_fd53707ff4_935 = _roots.bind(_Cell(value_935))
                                    finally:
                                        _roots.heap.poll()
                                    value_937 = _roots.keep(local_t2p_l8651_fd53707ff4_935)
                                    value_938 = _roots.keep(value_937)
                                value_939 = _Cell(value_938)
                                _roots.operands[-1].append(value_939)
                                with _roots.heap.scope_context:
                                    try:
                                        value_940 = -(1.0)
                                        value_941 = 2.0
                                        value_942 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_941,))
                                        value_943 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("DOMSTRING_SIZE_ERR", value_940, True, False, False, False, True, value_942, "", "", "")
                                        local_t2p_l8652_1dfcf40b99_943 = _roots.bind(_Cell(value_943))
                                    finally:
                                        _roots.heap.poll()
                                    value_945 = _roots.keep(local_t2p_l8652_1dfcf40b99_943)
                                    value_946 = _roots.keep(value_945)
                                value_947 = _Cell(value_946)
                                _roots.operands[-1].append(value_947)
                                with _roots.heap.scope_context:
                                    try:
                                        value_948 = -(1.0)
                                        value_949 = 3.0
                                        value_950 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_949,))
                                        value_951 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("HIERARCHY_REQUEST_ERR", value_948, True, False, False, False, True, value_950, "", "", "")
                                        local_t2p_l8653_bd47333bbb_951 = _roots.bind(_Cell(value_951))
                                    finally:
                                        _roots.heap.poll()
                                    value_953 = _roots.keep(local_t2p_l8653_bd47333bbb_951)
                                    value_954 = _roots.keep(value_953)
                                value_955 = _Cell(value_954)
                                _roots.operands[-1].append(value_955)
                                with _roots.heap.scope_context:
                                    try:
                                        value_956 = -(1.0)
                                        value_957 = 4.0
                                        value_958 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_957,))
                                        value_959 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("WRONG_DOCUMENT_ERR", value_956, True, False, False, False, True, value_958, "", "", "")
                                        local_t2p_l8654_4c9f9c3daa_959 = _roots.bind(_Cell(value_959))
                                    finally:
                                        _roots.heap.poll()
                                    value_961 = _roots.keep(local_t2p_l8654_4c9f9c3daa_959)
                                    value_962 = _roots.keep(value_961)
                                value_963 = _Cell(value_962)
                                _roots.operands[-1].append(value_963)
                                with _roots.heap.scope_context:
                                    try:
                                        value_964 = -(1.0)
                                        value_965 = 5.0
                                        value_966 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_965,))
                                        value_967 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INVALID_CHARACTER_ERR", value_964, True, False, False, False, True, value_966, "", "", "")
                                        local_t2p_l8655_903e4facf3_967 = _roots.bind(_Cell(value_967))
                                    finally:
                                        _roots.heap.poll()
                                    value_969 = _roots.keep(local_t2p_l8655_903e4facf3_967)
                                    value_970 = _roots.keep(value_969)
                                value_971 = _Cell(value_970)
                                _roots.operands[-1].append(value_971)
                                with _roots.heap.scope_context:
                                    try:
                                        value_972 = -(1.0)
                                        value_973 = 6.0
                                        value_974 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_973,))
                                        value_975 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NO_DATA_ALLOWED_ERR", value_972, True, False, False, False, True, value_974, "", "", "")
                                        local_t2p_l8656_fe50193ee3_975 = _roots.bind(_Cell(value_975))
                                    finally:
                                        _roots.heap.poll()
                                    value_977 = _roots.keep(local_t2p_l8656_fe50193ee3_975)
                                    value_978 = _roots.keep(value_977)
                                value_979 = _Cell(value_978)
                                _roots.operands[-1].append(value_979)
                                with _roots.heap.scope_context:
                                    try:
                                        value_980 = -(1.0)
                                        value_981 = 7.0
                                        value_982 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_981,))
                                        value_983 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NO_MODIFICATION_ALLOWED_ERR", value_980, True, False, False, False, True, value_982, "", "", "")
                                        local_t2p_l8657_249182362f_983 = _roots.bind(_Cell(value_983))
                                    finally:
                                        _roots.heap.poll()
                                    value_985 = _roots.keep(local_t2p_l8657_249182362f_983)
                                    value_986 = _roots.keep(value_985)
                                value_987 = _Cell(value_986)
                                _roots.operands[-1].append(value_987)
                                with _roots.heap.scope_context:
                                    try:
                                        value_988 = -(1.0)
                                        value_989 = 8.0
                                        value_990 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_989,))
                                        value_991 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NOT_FOUND_ERR", value_988, True, False, False, False, True, value_990, "", "", "")
                                        local_t2p_l8658_d5f597545a_991 = _roots.bind(_Cell(value_991))
                                    finally:
                                        _roots.heap.poll()
                                    value_993 = _roots.keep(local_t2p_l8658_d5f597545a_991)
                                    value_994 = _roots.keep(value_993)
                                value_995 = _Cell(value_994)
                                _roots.operands[-1].append(value_995)
                                with _roots.heap.scope_context:
                                    try:
                                        value_996 = -(1.0)
                                        value_997 = 9.0
                                        value_998 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_997,))
                                        value_999 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NOT_SUPPORTED_ERR", value_996, True, False, False, False, True, value_998, "", "", "")
                                        local_t2p_l8659_994cbd7beb_999 = _roots.bind(_Cell(value_999))
                                    finally:
                                        _roots.heap.poll()
                                    value_1001 = _roots.keep(local_t2p_l8659_994cbd7beb_999)
                                    value_1002 = _roots.keep(value_1001)
                                value_1003 = _Cell(value_1002)
                                _roots.operands[-1].append(value_1003)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1004 = -(1.0)
                                        value_1005 = 10.0
                                        value_1006 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1005,))
                                        value_1007 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INUSE_ATTRIBUTE_ERR", value_1004, True, False, False, False, True, value_1006, "", "", "")
                                        local_t2p_l8660_8153ae4bed_1007 = _roots.bind(_Cell(value_1007))
                                    finally:
                                        _roots.heap.poll()
                                    value_1009 = _roots.keep(local_t2p_l8660_8153ae4bed_1007)
                                    value_1010 = _roots.keep(value_1009)
                                value_1011 = _Cell(value_1010)
                                _roots.operands[-1].append(value_1011)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1012 = -(1.0)
                                        value_1013 = 11.0
                                        value_1014 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1013,))
                                        value_1015 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INVALID_STATE_ERR", value_1012, True, False, False, False, True, value_1014, "", "", "")
                                        local_t2p_l8661_3e2fc8f931_1015 = _roots.bind(_Cell(value_1015))
                                    finally:
                                        _roots.heap.poll()
                                    value_1017 = _roots.keep(local_t2p_l8661_3e2fc8f931_1015)
                                    value_1018 = _roots.keep(value_1017)
                                value_1019 = _Cell(value_1018)
                                _roots.operands[-1].append(value_1019)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1020 = -(1.0)
                                        value_1021 = 12.0
                                        value_1022 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1021,))
                                        value_1023 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("SYNTAX_ERR", value_1020, True, False, False, False, True, value_1022, "", "", "")
                                        local_t2p_l8662_f39d35117f_1023 = _roots.bind(_Cell(value_1023))
                                    finally:
                                        _roots.heap.poll()
                                    value_1025 = _roots.keep(local_t2p_l8662_f39d35117f_1023)
                                    value_1026 = _roots.keep(value_1025)
                                value_1027 = _Cell(value_1026)
                                _roots.operands[-1].append(value_1027)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1028 = -(1.0)
                                        value_1029 = 13.0
                                        value_1030 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1029,))
                                        value_1031 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INVALID_MODIFICATION_ERR", value_1028, True, False, False, False, True, value_1030, "", "", "")
                                        local_t2p_l8663_3cd5a75dac_1031 = _roots.bind(_Cell(value_1031))
                                    finally:
                                        _roots.heap.poll()
                                    value_1033 = _roots.keep(local_t2p_l8663_3cd5a75dac_1031)
                                    value_1034 = _roots.keep(value_1033)
                                value_1035 = _Cell(value_1034)
                                _roots.operands[-1].append(value_1035)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1036 = -(1.0)
                                        value_1037 = 14.0
                                        value_1038 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1037,))
                                        value_1039 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NAMESPACE_ERR", value_1036, True, False, False, False, True, value_1038, "", "", "")
                                        local_t2p_l8664_2ce462ffec_1039 = _roots.bind(_Cell(value_1039))
                                    finally:
                                        _roots.heap.poll()
                                    value_1041 = _roots.keep(local_t2p_l8664_2ce462ffec_1039)
                                    value_1042 = _roots.keep(value_1041)
                                value_1043 = _Cell(value_1042)
                                _roots.operands[-1].append(value_1043)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1044 = -(1.0)
                                        value_1045 = 15.0
                                        value_1046 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1045,))
                                        value_1047 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INVALID_ACCESS_ERR", value_1044, True, False, False, False, True, value_1046, "", "", "")
                                        local_t2p_l8665_992b089a45_1047 = _roots.bind(_Cell(value_1047))
                                    finally:
                                        _roots.heap.poll()
                                    value_1049 = _roots.keep(local_t2p_l8665_992b089a45_1047)
                                    value_1050 = _roots.keep(value_1049)
                                value_1051 = _Cell(value_1050)
                                _roots.operands[-1].append(value_1051)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1052 = -(1.0)
                                        value_1053 = 16.0
                                        value_1054 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1053,))
                                        value_1055 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("VALIDATION_ERR", value_1052, True, False, False, False, True, value_1054, "", "", "")
                                        local_t2p_l8666_c4ec30740f_1055 = _roots.bind(_Cell(value_1055))
                                    finally:
                                        _roots.heap.poll()
                                    value_1057 = _roots.keep(local_t2p_l8666_c4ec30740f_1055)
                                    value_1058 = _roots.keep(value_1057)
                                value_1059 = _Cell(value_1058)
                                _roots.operands[-1].append(value_1059)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1060 = -(1.0)
                                        value_1061 = 17.0
                                        value_1062 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1061,))
                                        value_1063 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("TYPE_MISMATCH_ERR", value_1060, True, False, False, False, True, value_1062, "", "", "")
                                        local_t2p_l8667_75c8ca1e93_1063 = _roots.bind(_Cell(value_1063))
                                    finally:
                                        _roots.heap.poll()
                                    value_1065 = _roots.keep(local_t2p_l8667_75c8ca1e93_1063)
                                    value_1066 = _roots.keep(value_1065)
                                value_1067 = _Cell(value_1066)
                                _roots.operands[-1].append(value_1067)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1068 = -(1.0)
                                        value_1069 = 18.0
                                        value_1070 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1069,))
                                        value_1071 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("SECURITY_ERR", value_1068, True, False, False, False, True, value_1070, "", "", "")
                                        local_t2p_l8668_70080e6f52_1071 = _roots.bind(_Cell(value_1071))
                                    finally:
                                        _roots.heap.poll()
                                    value_1073 = _roots.keep(local_t2p_l8668_70080e6f52_1071)
                                    value_1074 = _roots.keep(value_1073)
                                value_1075 = _Cell(value_1074)
                                _roots.operands[-1].append(value_1075)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1076 = -(1.0)
                                        value_1077 = 19.0
                                        value_1078 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1077,))
                                        value_1079 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("NETWORK_ERR", value_1076, True, False, False, False, True, value_1078, "", "", "")
                                        local_t2p_l8669_e2fdba1e63_1079 = _roots.bind(_Cell(value_1079))
                                    finally:
                                        _roots.heap.poll()
                                    value_1081 = _roots.keep(local_t2p_l8669_e2fdba1e63_1079)
                                    value_1082 = _roots.keep(value_1081)
                                value_1083 = _Cell(value_1082)
                                _roots.operands[-1].append(value_1083)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1084 = -(1.0)
                                        value_1085 = 20.0
                                        value_1086 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1085,))
                                        value_1087 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("ABORT_ERR", value_1084, True, False, False, False, True, value_1086, "", "", "")
                                        local_t2p_l8670_343f2f9550_1087 = _roots.bind(_Cell(value_1087))
                                    finally:
                                        _roots.heap.poll()
                                    value_1089 = _roots.keep(local_t2p_l8670_343f2f9550_1087)
                                    value_1090 = _roots.keep(value_1089)
                                value_1091 = _Cell(value_1090)
                                _roots.operands[-1].append(value_1091)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1092 = -(1.0)
                                        value_1093 = 21.0
                                        value_1094 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1093,))
                                        value_1095 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("URL_MISMATCH_ERR", value_1092, True, False, False, False, True, value_1094, "", "", "")
                                        local_t2p_l8671_b1551d1228_1095 = _roots.bind(_Cell(value_1095))
                                    finally:
                                        _roots.heap.poll()
                                    value_1097 = _roots.keep(local_t2p_l8671_b1551d1228_1095)
                                    value_1098 = _roots.keep(value_1097)
                                value_1099 = _Cell(value_1098)
                                _roots.operands[-1].append(value_1099)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1100 = -(1.0)
                                        value_1101 = 22.0
                                        value_1102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1101,))
                                        value_1103 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("QUOTA_EXCEEDED_ERR", value_1100, True, False, False, False, True, value_1102, "", "", "")
                                        local_t2p_l8672_caf5f53ce7_1103 = _roots.bind(_Cell(value_1103))
                                    finally:
                                        _roots.heap.poll()
                                    value_1105 = _roots.keep(local_t2p_l8672_caf5f53ce7_1103)
                                    value_1106 = _roots.keep(value_1105)
                                value_1107 = _Cell(value_1106)
                                _roots.operands[-1].append(value_1107)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1108 = -(1.0)
                                        value_1109 = 23.0
                                        value_1110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1109,))
                                        value_1111 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("TIMEOUT_ERR", value_1108, True, False, False, False, True, value_1110, "", "", "")
                                        local_t2p_l8673_7d37d5ee25_1111 = _roots.bind(_Cell(value_1111))
                                    finally:
                                        _roots.heap.poll()
                                    value_1113 = _roots.keep(local_t2p_l8673_7d37d5ee25_1111)
                                    value_1114 = _roots.keep(value_1113)
                                value_1115 = _Cell(value_1114)
                                _roots.operands[-1].append(value_1115)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1116 = -(1.0)
                                        value_1117 = 24.0
                                        value_1118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1117,))
                                        value_1119 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("INVALID_NODE_TYPE_ERR", value_1116, True, False, False, False, True, value_1118, "", "", "")
                                        local_t2p_l8674_e7d431ee06_1119 = _roots.bind(_Cell(value_1119))
                                    finally:
                                        _roots.heap.poll()
                                    value_1121 = _roots.keep(local_t2p_l8674_e7d431ee06_1119)
                                    value_1122 = _roots.keep(value_1121)
                                value_1123 = _Cell(value_1122)
                                _roots.operands[-1].append(value_1123)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1124 = -(1.0)
                                        value_1125 = 25.0
                                        value_1126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1125,))
                                        value_1127 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("DATA_CLONE_ERR", value_1124, True, False, False, False, True, value_1126, "", "", "")
                                        local_t2p_l8675_efd76f717c_1127 = _roots.bind(_Cell(value_1127))
                                    finally:
                                        _roots.heap.poll()
                                    value_1129 = _roots.keep(local_t2p_l8675_efd76f717c_1127)
                                    value_1130 = _roots.keep(value_1129)
                                value_1131 = _Cell(value_1130)
                                _roots.operands[-1].append(value_1131)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1133 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 25.0, False, True, True, False, False, value_1132, "DOMException.prototype.messaging_clone_symbol", "", "")
                                        local_t2p_l8676_13e8aa8a75_1133 = _roots.bind(_Cell(value_1133))
                                    finally:
                                        _roots.heap.poll()
                                    value_1135 = _roots.keep(local_t2p_l8676_13e8aa8a75_1133)
                                    value_1136 = _roots.keep(value_1135)
                                value_1137 = _Cell(value_1136)
                                _roots.operands[-1].append(value_1137)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1139 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 26.0, False, True, True, False, False, value_1138, "DOMException.prototype.messaging_deserialize_symbol", "", "")
                                        local_t2p_l8677_acdda145b6_1139 = _roots.bind(_Cell(value_1139))
                                    finally:
                                        _roots.heap.poll()
                                    value_1141 = _roots.keep(local_t2p_l8677_acdda145b6_1139)
                                    value_1142 = _roots.keep(value_1141)
                                value_1143 = _Cell(value_1142)
                                _roots.operands[-1].append(value_1143)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1144 = "DOMException"
                                        value_1145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1144,))
                                        value_1146 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 23.0, False, True, False, False, True, value_1145, "", "", "")
                                        local_t2p_l8678_537769290c_1146 = _roots.bind(_Cell(value_1146))
                                    finally:
                                        _roots.heap.poll()
                                    value_1148 = _roots.keep(local_t2p_l8678_537769290c_1146)
                                    value_1149 = _roots.keep(value_1148)
                                value_1150 = _Cell(value_1149)
                                _roots.operands[-1].append(value_1150)
                                value_1151 = _roots.keep(_Vector([value_910, value_917, value_924, value_931, value_939, value_947, value_955, value_963, value_971, value_979, value_987, value_995, value_1003, value_1011, value_1019, value_1027, value_1035, value_1043, value_1051, value_1059, value_1067, value_1075, value_1083, value_1091, value_1099, value_1107, value_1115, value_1123, value_1131, value_1137, value_1143, value_1150], 32))
                                local_t2p_l8679_bbbb75c358_1151 = _roots.bind(_Cell(value_1151))
                            value_1153 = _roots.keep(local_t2p_l8679_bbbb75c358_1151)
                            value_1154 = _roots.keep(value_1153)
                        _roots.operands[0].append(value_1154)
                        return value_1154
                else:
                    pass
            with _roots.heap.statement_context:
                value_1155 = local_t2p_l8520_639fde0238_0.get()
                value_1156 = value_1155 == "DOMException.instance"
                if value_1156:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1157 = -(1.0)
                                        value_1158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1159 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("stack", value_1157, False, True, False, True, False, value_1158, "", "DOMException.instance.stack:get", "DOMException.instance.stack:set")
                                        local_t2p_l8680_76a8385da9_1159 = _roots.bind(_Cell(value_1159))
                                    finally:
                                        _roots.heap.poll()
                                    value_1161 = _roots.keep(local_t2p_l8680_76a8385da9_1159)
                                    value_1162 = _roots.keep(value_1161)
                                value_1163 = _Cell(value_1162)
                                _roots.operands[-1].append(value_1163)
                                value_1164 = _roots.keep(_Vector([value_1163], 1))
                                local_t2p_l8681_e4548cf0e8_1164 = _roots.bind(_Cell(value_1164))
                            value_1166 = _roots.keep(local_t2p_l8681_e4548cf0e8_1164)
                            value_1167 = _roots.keep(value_1166)
                        _roots.operands[0].append(value_1167)
                        return value_1167
                else:
                    pass
            with _roots.heap.statement_context:
                value_1168 = local_t2p_l8520_639fde0238_0.get()
                value_1169 = value_1168 == "MessageChannel"
                if value_1169:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1170 = -(1.0)
                                        value_1171 = 0.0
                                        value_1172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1171,))
                                        value_1173 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("length", value_1170, False, True, False, False, True, value_1172, "", "", "")
                                        local_t2p_l8682_447a7005e2_1173 = _roots.bind(_Cell(value_1173))
                                    finally:
                                        _roots.heap.poll()
                                    value_1175 = _roots.keep(local_t2p_l8682_447a7005e2_1173)
                                    value_1176 = _roots.keep(value_1175)
                                value_1177 = _Cell(value_1176)
                                _roots.operands[-1].append(value_1177)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1178 = -(1.0)
                                        value_1179 = "MessageChannel"
                                        value_1180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1179,))
                                        value_1181 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("name", value_1178, False, True, False, False, True, value_1180, "", "", "")
                                        local_t2p_l8683_9cad1d0f22_1181 = _roots.bind(_Cell(value_1181))
                                    finally:
                                        _roots.heap.poll()
                                    value_1183 = _roots.keep(local_t2p_l8683_9cad1d0f22_1181)
                                    value_1184 = _roots.keep(value_1183)
                                value_1185 = _Cell(value_1184)
                                _roots.operands[-1].append(value_1185)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1186 = -(1.0)
                                        value_1187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1188 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("arguments", value_1186, False, False, False, False, False, value_1187, "", "", "")
                                        local_t2p_l8684_8af792d79b_1188 = _roots.bind(_Cell(value_1188))
                                    finally:
                                        _roots.heap.poll()
                                    value_1190 = _roots.keep(local_t2p_l8684_8af792d79b_1188)
                                    value_1191 = _roots.keep(value_1190)
                                value_1192 = _Cell(value_1191)
                                _roots.operands[-1].append(value_1192)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1193 = -(1.0)
                                        value_1194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1195 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("caller", value_1193, False, False, False, False, False, value_1194, "", "", "")
                                        local_t2p_l8685_d076e74253_1195 = _roots.bind(_Cell(value_1195))
                                    finally:
                                        _roots.heap.poll()
                                    value_1197 = _roots.keep(local_t2p_l8685_d076e74253_1195)
                                    value_1198 = _roots.keep(value_1197)
                                value_1199 = _Cell(value_1198)
                                _roots.operands[-1].append(value_1199)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1200 = -(1.0)
                                        value_1201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1202 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("prototype", value_1200, False, False, True, False, False, value_1201, "", "", "")
                                        local_t2p_l8686_7786e5ba05_1202 = _roots.bind(_Cell(value_1202))
                                    finally:
                                        _roots.heap.poll()
                                    value_1204 = _roots.keep(local_t2p_l8686_7786e5ba05_1202)
                                    value_1205 = _roots.keep(value_1204)
                                value_1206 = _Cell(value_1205)
                                _roots.operands[-1].append(value_1206)
                                value_1207 = _roots.keep(_Vector([value_1177, value_1185, value_1192, value_1199, value_1206], 5))
                                local_t2p_l8687_8115c9b34a_1207 = _roots.bind(_Cell(value_1207))
                            value_1209 = _roots.keep(local_t2p_l8687_8115c9b34a_1207)
                            value_1210 = _roots.keep(value_1209)
                        _roots.operands[0].append(value_1210)
                        return value_1210
                else:
                    pass
            with _roots.heap.statement_context:
                value_1211 = local_t2p_l8520_639fde0238_0.get()
                value_1212 = value_1211 == "MessageChannel.prototype"
                if value_1212:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1213 = -(1.0)
                                        value_1214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1215 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("constructor", value_1213, False, True, True, False, False, value_1214, "MessageChannel.prototype.constructor", "", "")
                                        local_t2p_l8688_3c4b655048_1215 = _roots.bind(_Cell(value_1215))
                                    finally:
                                        _roots.heap.poll()
                                    value_1217 = _roots.keep(local_t2p_l8688_3c4b655048_1215)
                                    value_1218 = _roots.keep(value_1217)
                                value_1219 = _Cell(value_1218)
                                _roots.operands[-1].append(value_1219)
                                value_1220 = _roots.keep(_Vector([value_1219], 1))
                                local_t2p_l8689_327d988a54_1220 = _roots.bind(_Cell(value_1220))
                            value_1222 = _roots.keep(local_t2p_l8689_327d988a54_1220)
                            value_1223 = _roots.keep(value_1222)
                        _roots.operands[0].append(value_1223)
                        return value_1223
                else:
                    pass
            with _roots.heap.statement_context:
                value_1224 = local_t2p_l8520_639fde0238_0.get()
                value_1225 = value_1224 == "MessageChannel.instance"
                if value_1225:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1226 = -(1.0)
                                        value_1227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1228 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("port1", value_1226, True, True, True, False, False, value_1227, "", "", "")
                                        local_t2p_l8690_6255b5092b_1228 = _roots.bind(_Cell(value_1228))
                                    finally:
                                        _roots.heap.poll()
                                    value_1230 = _roots.keep(local_t2p_l8690_6255b5092b_1228)
                                    value_1231 = _roots.keep(value_1230)
                                value_1232 = _Cell(value_1231)
                                _roots.operands[-1].append(value_1232)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1233 = -(1.0)
                                        value_1234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1235 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("port2", value_1233, True, True, True, False, False, value_1234, "", "", "")
                                        local_t2p_l8691_62e7f74b7f_1235 = _roots.bind(_Cell(value_1235))
                                    finally:
                                        _roots.heap.poll()
                                    value_1237 = _roots.keep(local_t2p_l8691_62e7f74b7f_1235)
                                    value_1238 = _roots.keep(value_1237)
                                value_1239 = _Cell(value_1238)
                                _roots.operands[-1].append(value_1239)
                                value_1240 = _roots.keep(_Vector([value_1232, value_1239], 2))
                                local_t2p_l8692_3a489c1c18_1240 = _roots.bind(_Cell(value_1240))
                            value_1242 = _roots.keep(local_t2p_l8692_3a489c1c18_1240)
                            value_1243 = _roots.keep(value_1242)
                        _roots.operands[0].append(value_1243)
                        return value_1243
                else:
                    pass
            with _roots.heap.statement_context:
                value_1244 = local_t2p_l8520_639fde0238_0.get()
                value_1245 = value_1244 == "MessagePort"
                if value_1245:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1246 = -(1.0)
                                        value_1247 = 0.0
                                        value_1248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1247,))
                                        value_1249 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("length", value_1246, False, True, False, False, True, value_1248, "", "", "")
                                        local_t2p_l8693_6868e41c8a_1249 = _roots.bind(_Cell(value_1249))
                                    finally:
                                        _roots.heap.poll()
                                    value_1251 = _roots.keep(local_t2p_l8693_6868e41c8a_1249)
                                    value_1252 = _roots.keep(value_1251)
                                value_1253 = _Cell(value_1252)
                                _roots.operands[-1].append(value_1253)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1254 = -(1.0)
                                        value_1255 = "MessagePort"
                                        value_1256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1255,))
                                        value_1257 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("name", value_1254, False, True, False, False, True, value_1256, "", "", "")
                                        local_t2p_l8694_07ccf5dffe_1257 = _roots.bind(_Cell(value_1257))
                                    finally:
                                        _roots.heap.poll()
                                    value_1259 = _roots.keep(local_t2p_l8694_07ccf5dffe_1257)
                                    value_1260 = _roots.keep(value_1259)
                                value_1261 = _Cell(value_1260)
                                _roots.operands[-1].append(value_1261)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1262 = -(1.0)
                                        value_1263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1264 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("arguments", value_1262, False, False, False, False, False, value_1263, "", "", "")
                                        local_t2p_l8695_000974786d_1264 = _roots.bind(_Cell(value_1264))
                                    finally:
                                        _roots.heap.poll()
                                    value_1266 = _roots.keep(local_t2p_l8695_000974786d_1264)
                                    value_1267 = _roots.keep(value_1266)
                                value_1268 = _Cell(value_1267)
                                _roots.operands[-1].append(value_1268)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1269 = -(1.0)
                                        value_1270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1271 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("caller", value_1269, False, False, False, False, False, value_1270, "", "", "")
                                        local_t2p_l8696_af7e592c4f_1271 = _roots.bind(_Cell(value_1271))
                                    finally:
                                        _roots.heap.poll()
                                    value_1273 = _roots.keep(local_t2p_l8696_af7e592c4f_1271)
                                    value_1274 = _roots.keep(value_1273)
                                value_1275 = _Cell(value_1274)
                                _roots.operands[-1].append(value_1275)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1276 = -(1.0)
                                        value_1277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1278 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("prototype", value_1276, False, False, True, False, False, value_1277, "", "", "")
                                        local_t2p_l8697_3a3f90e50b_1278 = _roots.bind(_Cell(value_1278))
                                    finally:
                                        _roots.heap.poll()
                                    value_1280 = _roots.keep(local_t2p_l8697_3a3f90e50b_1278)
                                    value_1281 = _roots.keep(value_1280)
                                value_1282 = _Cell(value_1281)
                                _roots.operands[-1].append(value_1282)
                                value_1283 = _roots.keep(_Vector([value_1253, value_1261, value_1268, value_1275, value_1282], 5))
                                local_t2p_l8698_2b1e758301_1283 = _roots.bind(_Cell(value_1283))
                            value_1285 = _roots.keep(local_t2p_l8698_2b1e758301_1283)
                            value_1286 = _roots.keep(value_1285)
                        _roots.operands[0].append(value_1286)
                        return value_1286
                else:
                    pass
            with _roots.heap.statement_context:
                value_1287 = local_t2p_l8520_639fde0238_0.get()
                value_1288 = value_1287 == "MessagePort.prototype"
                if value_1288:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1289 = -(1.0)
                                        value_1290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1291 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("postMessage", value_1289, True, True, True, False, False, value_1290, "MessagePort.prototype.postMessage", "", "")
                                        local_t2p_l8699_26ba2071c2_1291 = _roots.bind(_Cell(value_1291))
                                    finally:
                                        _roots.heap.poll()
                                    value_1293 = _roots.keep(local_t2p_l8699_26ba2071c2_1291)
                                    value_1294 = _roots.keep(value_1293)
                                value_1295 = _Cell(value_1294)
                                _roots.operands[-1].append(value_1295)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1296 = -(1.0)
                                        value_1297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1298 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("start", value_1296, True, True, True, False, False, value_1297, "MessagePort.prototype.start", "", "")
                                        local_t2p_l8700_7a757944d4_1298 = _roots.bind(_Cell(value_1298))
                                    finally:
                                        _roots.heap.poll()
                                    value_1300 = _roots.keep(local_t2p_l8700_7a757944d4_1298)
                                    value_1301 = _roots.keep(value_1300)
                                value_1302 = _Cell(value_1301)
                                _roots.operands[-1].append(value_1302)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1303 = -(1.0)
                                        value_1304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1305 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("constructor", value_1303, False, True, True, False, False, value_1304, "MessagePort.prototype.constructor", "", "")
                                        local_t2p_l8701_9d8055f880_1305 = _roots.bind(_Cell(value_1305))
                                    finally:
                                        _roots.heap.poll()
                                    value_1307 = _roots.keep(local_t2p_l8701_9d8055f880_1305)
                                    value_1308 = _roots.keep(value_1307)
                                value_1309 = _Cell(value_1308)
                                _roots.operands[-1].append(value_1309)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1310 = -(1.0)
                                        value_1311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1312 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("ref", value_1310, True, True, True, False, False, value_1311, "MessagePort.prototype.ref", "", "")
                                        local_t2p_l8702_9d0df49432_1312 = _roots.bind(_Cell(value_1312))
                                    finally:
                                        _roots.heap.poll()
                                    value_1314 = _roots.keep(local_t2p_l8702_9d0df49432_1312)
                                    value_1315 = _roots.keep(value_1314)
                                value_1316 = _Cell(value_1315)
                                _roots.operands[-1].append(value_1316)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1317 = -(1.0)
                                        value_1318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1319 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("unref", value_1317, True, True, True, False, False, value_1318, "MessagePort.prototype.unref", "", "")
                                        local_t2p_l8703_d3192f230a_1319 = _roots.bind(_Cell(value_1319))
                                    finally:
                                        _roots.heap.poll()
                                    value_1321 = _roots.keep(local_t2p_l8703_d3192f230a_1319)
                                    value_1322 = _roots.keep(value_1321)
                                value_1323 = _Cell(value_1322)
                                _roots.operands[-1].append(value_1323)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1324 = -(1.0)
                                        value_1325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1326 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("hasRef", value_1324, True, True, True, False, False, value_1325, "MessagePort.prototype.hasRef", "", "")
                                        local_t2p_l8704_9dae639a52_1326 = _roots.bind(_Cell(value_1326))
                                    finally:
                                        _roots.heap.poll()
                                    value_1328 = _roots.keep(local_t2p_l8704_9dae639a52_1326)
                                    value_1329 = _roots.keep(value_1328)
                                value_1330 = _Cell(value_1329)
                                _roots.operands[-1].append(value_1330)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1331 = -(1.0)
                                        value_1332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1333 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("onmessage", value_1331, True, True, False, True, False, value_1332, "", "MessagePort.prototype.onmessage:get", "MessagePort.prototype.onmessage:set")
                                        local_t2p_l8705_dbb9c6301a_1333 = _roots.bind(_Cell(value_1333))
                                    finally:
                                        _roots.heap.poll()
                                    value_1335 = _roots.keep(local_t2p_l8705_dbb9c6301a_1333)
                                    value_1336 = _roots.keep(value_1335)
                                value_1337 = _Cell(value_1336)
                                _roots.operands[-1].append(value_1337)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1338 = -(1.0)
                                        value_1339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1340 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("onmessageerror", value_1338, True, True, False, True, False, value_1339, "", "MessagePort.prototype.onmessageerror:get", "MessagePort.prototype.onmessageerror:set")
                                        local_t2p_l8706_b0ec3e86d5_1340 = _roots.bind(_Cell(value_1340))
                                    finally:
                                        _roots.heap.poll()
                                    value_1342 = _roots.keep(local_t2p_l8706_b0ec3e86d5_1340)
                                    value_1343 = _roots.keep(value_1342)
                                value_1344 = _Cell(value_1343)
                                _roots.operands[-1].append(value_1344)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1345 = -(1.0)
                                        value_1346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1347 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("close", value_1345, True, True, True, False, False, value_1346, "MessagePort.prototype.close", "", "")
                                        local_t2p_l8707_e1e054b221_1347 = _roots.bind(_Cell(value_1347))
                                    finally:
                                        _roots.heap.poll()
                                    value_1349 = _roots.keep(local_t2p_l8707_e1e054b221_1347)
                                    value_1350 = _roots.keep(value_1349)
                                value_1351 = _Cell(value_1350)
                                _roots.operands[-1].append(value_1351)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1353 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 9.0, False, False, False, False, False, value_1352, "MessagePort.prototype.kCreateEvent", "", "")
                                        local_t2p_l8708_5b9435a855_1353 = _roots.bind(_Cell(value_1353))
                                    finally:
                                        _roots.heap.poll()
                                    value_1355 = _roots.keep(local_t2p_l8708_5b9435a855_1353)
                                    value_1356 = _roots.keep(value_1355)
                                value_1357 = _Cell(value_1356)
                                _roots.operands[-1].append(value_1357)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1359 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 19.0, True, False, False, False, False, value_1358, "MessagePort.prototype.oninit", "", "")
                                        local_t2p_l8709_be236dc978_1359 = _roots.bind(_Cell(value_1359))
                                    finally:
                                        _roots.heap.poll()
                                    value_1361 = _roots.keep(local_t2p_l8709_be236dc978_1359)
                                    value_1362 = _roots.keep(value_1361)
                                value_1363 = _Cell(value_1362)
                                _roots.operands[-1].append(value_1363)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1365 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 20.0, False, False, False, False, False, value_1364, "MessagePort.prototype.handle_onclose", "", "")
                                        local_t2p_l8710_4e11fcf149_1365 = _roots.bind(_Cell(value_1365))
                                    finally:
                                        _roots.heap.poll()
                                    value_1367 = _roots.keep(local_t2p_l8710_4e11fcf149_1365)
                                    value_1368 = _roots.keep(value_1367)
                                value_1369 = _Cell(value_1368)
                                _roots.operands[-1].append(value_1369)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1371 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 22.0, False, False, False, False, False, value_1370, "MessagePort.prototype.nodejs.util.inspect.custom", "", "")
                                        local_t2p_l8711_03a0159d96_1371 = _roots.bind(_Cell(value_1371))
                                    finally:
                                        _roots.heap.poll()
                                    value_1373 = _roots.keep(local_t2p_l8711_03a0159d96_1371)
                                    value_1374 = _roots.keep(value_1373)
                                value_1375 = _Cell(value_1374)
                                _roots.operands[-1].append(value_1375)
                                value_1376 = _roots.keep(_Vector([value_1295, value_1302, value_1309, value_1316, value_1323, value_1330, value_1337, value_1344, value_1351, value_1357, value_1363, value_1369, value_1375], 13))
                                local_t2p_l8712_4f99a7ad0c_1376 = _roots.bind(_Cell(value_1376))
                            value_1378 = _roots.keep(local_t2p_l8712_4f99a7ad0c_1376)
                            value_1379 = _roots.keep(value_1378)
                        _roots.operands[0].append(value_1379)
                        return value_1379
                else:
                    pass
            with _roots.heap.statement_context:
                value_1380 = local_t2p_l8520_639fde0238_0.get()
                value_1381 = value_1380 == "MessagePort.instance"
                if value_1381:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1383 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 12.0, True, True, True, False, False, value_1382, "", "", "")
                                        local_t2p_l8713_a06c5b02fa_1383 = _roots.bind(_Cell(value_1383))
                                    finally:
                                        _roots.heap.poll()
                                    value_1385 = _roots.keep(local_t2p_l8713_a06c5b02fa_1383)
                                    value_1386 = _roots.keep(value_1385)
                                value_1387 = _Cell(value_1386)
                                _roots.operands[-1].append(value_1387)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1388 = 10.0
                                        value_1389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1388,))
                                        value_1390 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 14.0, True, True, True, False, True, value_1389, "", "", "")
                                        local_t2p_l8714_527c0f9454_1390 = _roots.bind(_Cell(value_1390))
                                    finally:
                                        _roots.heap.poll()
                                    value_1392 = _roots.keep(local_t2p_l8714_527c0f9454_1390)
                                    value_1393 = _roots.keep(value_1392)
                                value_1394 = _Cell(value_1393)
                                _roots.operands[-1].append(value_1394)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1395 = False
                                        value_1396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_1395,))
                                        value_1397 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 15.0, True, True, True, False, True, value_1396, "", "", "")
                                        local_t2p_l8715_db4f7bef7c_1397 = _roots.bind(_Cell(value_1397))
                                    finally:
                                        _roots.heap.poll()
                                    value_1399 = _roots.keep(local_t2p_l8715_db4f7bef7c_1397)
                                    value_1400 = _roots.keep(value_1399)
                                value_1401 = _Cell(value_1400)
                                _roots.operands[-1].append(value_1401)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1403 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 13.0, True, True, True, False, False, value_1402, "", "", "")
                                        local_t2p_l8716_4586440cd7_1403 = _roots.bind(_Cell(value_1403))
                                    finally:
                                        _roots.heap.poll()
                                    value_1405 = _roots.keep(local_t2p_l8716_4586440cd7_1403)
                                    value_1406 = _roots.keep(value_1405)
                                value_1407 = _Cell(value_1406)
                                _roots.operands[-1].append(value_1407)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1409 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 6.0, True, True, True, False, False, value_1408, "MessagePort.instance.kNewListener", "", "")
                                        local_t2p_l8717_bc2f2c87c9_1409 = _roots.bind(_Cell(value_1409))
                                    finally:
                                        _roots.heap.poll()
                                    value_1411 = _roots.keep(local_t2p_l8717_bc2f2c87c9_1409)
                                    value_1412 = _roots.keep(value_1411)
                                value_1413 = _Cell(value_1412)
                                _roots.operands[-1].append(value_1413)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1415 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 7.0, True, True, True, False, False, value_1414, "MessagePort.instance.kRemoveListener", "", "")
                                        local_t2p_l8718_ecfa66af74_1415 = _roots.bind(_Cell(value_1415))
                                    finally:
                                        _roots.heap.poll()
                                    value_1417 = _roots.keep(local_t2p_l8718_ecfa66af74_1415)
                                    value_1418 = _roots.keep(value_1417)
                                value_1419 = _Cell(value_1418)
                                _roots.operands[-1].append(value_1419)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1421 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("", 21.0, True, True, True, False, True, value_1420, "", "", "")
                                        local_t2p_l8719_d69d713e25_1421 = _roots.bind(_Cell(value_1421))
                                    finally:
                                        _roots.heap.poll()
                                    value_1423 = _roots.keep(local_t2p_l8719_d69d713e25_1421)
                                    value_1424 = _roots.keep(value_1423)
                                value_1425 = _Cell(value_1424)
                                _roots.operands[-1].append(value_1425)
                                value_1426 = _roots.keep(_Vector([value_1387, value_1394, value_1401, value_1407, value_1413, value_1419, value_1425], 7))
                                local_t2p_l8720_26aba180d9_1426 = _roots.bind(_Cell(value_1426))
                            value_1428 = _roots.keep(local_t2p_l8720_26aba180d9_1426)
                            value_1429 = _roots.keep(value_1428)
                        _roots.operands[0].append(value_1429)
                        return value_1429
                else:
                    pass
            with _roots.heap.statement_context:
                value_1430 = local_t2p_l8520_639fde0238_0.get()
                value_1431 = value_1430 == "MessagePortCloseEvent"
                if value_1431:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1432 = -(1.0)
                                        value_1433 = 0.0
                                        value_1434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_1433,))
                                        value_1435 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("length", value_1432, False, True, False, False, True, value_1434, "", "", "")
                                        local_t2p_l8721_7f3bcd0eba_1435 = _roots.bind(_Cell(value_1435))
                                    finally:
                                        _roots.heap.poll()
                                    value_1437 = _roots.keep(local_t2p_l8721_7f3bcd0eba_1435)
                                    value_1438 = _roots.keep(value_1437)
                                value_1439 = _Cell(value_1438)
                                _roots.operands[-1].append(value_1439)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1440 = -(1.0)
                                        value_1441 = "MessagePortCloseEvent"
                                        value_1442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_1441,))
                                        value_1443 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("name", value_1440, False, True, False, False, True, value_1442, "", "", "")
                                        local_t2p_l8722_878e1483db_1443 = _roots.bind(_Cell(value_1443))
                                    finally:
                                        _roots.heap.poll()
                                    value_1445 = _roots.keep(local_t2p_l8722_878e1483db_1443)
                                    value_1446 = _roots.keep(value_1445)
                                value_1447 = _Cell(value_1446)
                                _roots.operands[-1].append(value_1447)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1448 = -(1.0)
                                        value_1449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1450 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("prototype", value_1448, False, False, False, False, False, value_1449, "", "", "")
                                        local_t2p_l8723_5e5442b228_1450 = _roots.bind(_Cell(value_1450))
                                    finally:
                                        _roots.heap.poll()
                                    value_1452 = _roots.keep(local_t2p_l8723_5e5442b228_1450)
                                    value_1453 = _roots.keep(value_1452)
                                value_1454 = _Cell(value_1453)
                                _roots.operands[-1].append(value_1454)
                                value_1455 = _roots.keep(_Vector([value_1439, value_1447, value_1454], 3))
                                local_t2p_l8724_6c2283a21c_1455 = _roots.bind(_Cell(value_1455))
                            value_1457 = _roots.keep(local_t2p_l8724_6c2283a21c_1455)
                            value_1458 = _roots.keep(value_1457)
                        _roots.operands[0].append(value_1458)
                        return value_1458
                else:
                    pass
            with _roots.heap.statement_context:
                value_1459 = local_t2p_l8520_639fde0238_0.get()
                value_1460 = value_1459 == "MessagePortCloseEvent.prototype"
                if value_1460:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1461 = -(1.0)
                                        value_1462 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_1463 = Type_t2p_rt_event_metadata_ts_EventNativeProp_f5ad34a93f("constructor", value_1461, False, True, True, False, False, value_1462, "MessagePortCloseEvent.prototype.constructor", "", "")
                                        local_t2p_l8725_4990b0625e_1463 = _roots.bind(_Cell(value_1463))
                                    finally:
                                        _roots.heap.poll()
                                    value_1465 = _roots.keep(local_t2p_l8725_4990b0625e_1463)
                                    value_1466 = _roots.keep(value_1465)
                                value_1467 = _Cell(value_1466)
                                _roots.operands[-1].append(value_1467)
                                value_1468 = _roots.keep(_Vector([value_1467], 1))
                                local_t2p_l8726_2b9c578e26_1468 = _roots.bind(_Cell(value_1468))
                            value_1470 = _roots.keep(local_t2p_l8726_2b9c578e26_1468)
                            value_1471 = _roots.keep(value_1470)
                        _roots.operands[0].append(value_1471)
                        return value_1471
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1472 = _Vector([], 0)
                        local_t2p_l8727_7af17a8973_1472 = _roots.bind(_Cell(value_1472))
                    finally:
                        _roots.heap.poll()
                    value_1474 = _roots.keep(local_t2p_l8727_7af17a8973_1472)
                    value_1475 = _roots.keep(value_1474)
                _roots.operands[0].append(value_1475)
                return value_1475
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_metadata_ts_eventNativeDomC_307b6c2cc7(state, local_t2p_l8728_1ecf453490_0) -> float:
    "Generated function: fn_t2p_rt_event_metadata_ts_eventNativeDomC_307b6c2cc7"
    with state._heap.frame(state, (local_t2p_l8728_1ecf453490_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l8728_1ecf453490_0.get()
                value_3 = value_2 == "IndexSizeError"
                if value_3:
                    try:
                        return 1.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_4 = local_t2p_l8728_1ecf453490_0.get()
                value_5 = value_4 == "DOMStringSizeError"
                if value_5:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_6 = local_t2p_l8728_1ecf453490_0.get()
                value_7 = value_6 == "HierarchyRequestError"
                if value_7:
                    try:
                        return 3.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l8728_1ecf453490_0.get()
                value_9 = value_8 == "WrongDocumentError"
                if value_9:
                    try:
                        return 4.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = local_t2p_l8728_1ecf453490_0.get()
                value_11 = value_10 == "InvalidCharacterError"
                if value_11:
                    try:
                        return 5.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_12 = local_t2p_l8728_1ecf453490_0.get()
                value_13 = value_12 == "NoDataAllowedError"
                if value_13:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l8728_1ecf453490_0.get()
                value_15 = value_14 == "NoModificationAllowedError"
                if value_15:
                    try:
                        return 7.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_16 = local_t2p_l8728_1ecf453490_0.get()
                value_17 = value_16 == "NotFoundError"
                if value_17:
                    try:
                        return 8.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_18 = local_t2p_l8728_1ecf453490_0.get()
                value_19 = value_18 == "NotSupportedError"
                if value_19:
                    try:
                        return 9.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l8728_1ecf453490_0.get()
                value_21 = value_20 == "InUseAttributeError"
                if value_21:
                    try:
                        return 10.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = local_t2p_l8728_1ecf453490_0.get()
                value_23 = value_22 == "InvalidStateError"
                if value_23:
                    try:
                        return 11.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_24 = local_t2p_l8728_1ecf453490_0.get()
                value_25 = value_24 == "SyntaxError"
                if value_25:
                    try:
                        return 12.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l8728_1ecf453490_0.get()
                value_27 = value_26 == "InvalidModificationError"
                if value_27:
                    try:
                        return 13.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_28 = local_t2p_l8728_1ecf453490_0.get()
                value_29 = value_28 == "NamespaceError"
                if value_29:
                    try:
                        return 14.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_30 = local_t2p_l8728_1ecf453490_0.get()
                value_31 = value_30 == "InvalidAccessError"
                if value_31:
                    try:
                        return 15.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l8728_1ecf453490_0.get()
                value_33 = value_32 == "ValidationError"
                if value_33:
                    try:
                        return 0.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_34 = local_t2p_l8728_1ecf453490_0.get()
                value_35 = value_34 == "TypeMismatchError"
                if value_35:
                    try:
                        return 17.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_36 = local_t2p_l8728_1ecf453490_0.get()
                value_37 = value_36 == "SecurityError"
                if value_37:
                    try:
                        return 18.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l8728_1ecf453490_0.get()
                value_39 = value_38 == "NetworkError"
                if value_39:
                    try:
                        return 19.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_40 = local_t2p_l8728_1ecf453490_0.get()
                value_41 = value_40 == "AbortError"
                if value_41:
                    try:
                        return 20.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_42 = local_t2p_l8728_1ecf453490_0.get()
                value_43 = value_42 == "URLMismatchError"
                if value_43:
                    try:
                        return 21.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l8728_1ecf453490_0.get()
                value_45 = value_44 == "QuotaExceededError"
                if value_45:
                    try:
                        return 22.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_46 = local_t2p_l8728_1ecf453490_0.get()
                value_47 = value_46 == "TimeoutError"
                if value_47:
                    try:
                        return 23.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_48 = local_t2p_l8728_1ecf453490_0.get()
                value_49 = value_48 == "InvalidNodeTypeError"
                if value_49:
                    try:
                        return 24.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_50 = local_t2p_l8728_1ecf453490_0.get()
                value_51 = value_50 == "DataCloneError"
                if value_51:
                    try:
                        return 25.0
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                return 0.0
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_event_metadata_ts_t2p_inert_stati_55eb090063(state) -> None:
    "Generated function: fn_t2p_rt_event_metadata_ts_t2p_inert_stati_55eb090063"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
