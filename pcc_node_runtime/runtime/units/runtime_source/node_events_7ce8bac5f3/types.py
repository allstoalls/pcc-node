# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_events_ts_JsNodeEvent_966____986d98086e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663635373636353665373437333566373437335f73346137333465366636343635343537363635366537343566333933363336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10, field11, field12]
        self._addressed = 0

    @property
    def _slot_slots_3b478a0a3f(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(2)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(3)

    @property
    def _slot_target_34a04005bc(self):
        return self._cell(4)

    @property
    def _slot_dispatching_601cd8defc(self):
        return self._cell(5)

    @property
    def _slot_passive_a7f1d7bc21(self):
        return self._cell(6)

    @property
    def _slot_immediate_251ce3daf8(self):
        return self._cell(7)

    @property
    def _slot_propagation_4cab3438b8(self):
        return self._cell(8)

    @property
    def _slot_cancelable_0352037596(self):
        return self._cell(9)

    @property
    def _slot_cancelled_8b47045eb7(self):
        return self._cell(10)

    @property
    def _slot_bubbles_2ea0d25e51(self):
        return self._cell(11)

    @property
    def _slot_composed_5823ce42f8(self):
        return self._cell(12)

class Type_t2p_rt_node_events_ts_Listener_1343____07f6311641(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663635373636353665373437333566373437335f733463363937333734363536653635373235663331333333343333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8]
        self._addressed = 0

    @property
    def _slot_previous_6da0633528(self):
        return self._cell(0)

    @property
    def _slot_next_c6c1c9a9c8(self):
        return self._cell(1)

    @property
    def _slot_listener_c4c05d40a8(self):
        return self._cell(2)

    @property
    def _slot_removed_e1f79758cc(self):
        return self._cell(3)

    @property
    def _slot_once_200651a8b2(self):
        return self._cell(4)

    @property
    def _slot_capture_460ee6aa3a(self):
        return self._cell(5)

    @property
    def _slot_passive_a7f1d7bc21(self):
        return self._cell(6)

    @property
    def _slot_nodeStyle_8b5deb8f2f(self):
        return self._cell(7)

    @property
    def _slot_resist_7e3257a014(self):
        return self._cell(8)

class Type_t2p_rt_node_events_ts_ListenerRoot_1528__031f89104a(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663635373636353665373437333566373437335f7334633639373337343635366536353732353236663666373435663331333533323338"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(0)

    @property
    def _slot_size_ccdcbe846f(self):
        return self._cell(1)

    @property
    def _slot_sentinel_2b7847b7b7(self):
        return self._cell(2)

    @property
    def _slot_resist_7e3257a014(self):
        return self._cell(3)

class Type_t2p_rt_node_events_ts_EventHandler_1619__a42f68916b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663635373636353665373437333566373437335f7334353736363536653734343836313665363436633635373235663331333633313339"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_type_1303c06b0b(self):
        return self._cell(0)

    @property
    def _slot_wrapper_a622b10ddc(self):
        return self._cell(1)

class Type_t2p_rt_node_events_ts_JsNodeTarget_1684__7ec7e8bcaa(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663635373636353665373437333566373437335f7334613733346536663634363535343631373236373635373435663331333633383334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_receiver_81bae876b7(self):
        return self._cell(0)

    @property
    def _slot_roots_a4e3c20a32(self):
        return self._cell(1)

    @property
    def _slot_handlers_f885d41a92(self):
        return self._cell(2)

    @property
    def _slot_maxListeners_41d09685e8(self):
        return self._cell(3)

    @property
    def _slot_warned_da0e6487d4(self):
        return self._cell(4)

    @property
    def _slot_makeEvent_a34a7ec430(self):
        return self._cell(5)

    @property
    def _slot_added_279b8a60f4(self):
        return self._cell(6)

    @property
    def _slot_removed_e1f79758cc(self):
        return self._cell(7)

    @property
    def _slot_error_ca00fccfb4(self):
        return self._cell(8)

    @property
    def _slot_warning_4bd9354bb6(self):
        return self._cell(9)

class Type_t2p_rt_node_events_ts_JsNodeEventSlots_6_1c13b583f4:
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663635373636353665373437333566373437335f7334613733346536663634363534353736363536653734353336633666373437333566333633383330"
    __slots__ = ('tag', 'cells')

    def __init__(self, tag, cells):
        self.tag = tag
        self.cells = cells

    def _direct_children(self):
        return (self.cells,)

class Type_t2p_rt_node_events_ts_Link_1247____af1c3d8b34(_FlatEnum):
    "Source enumeration: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566366536663634363535663635373636353665373437333566373437335f73346336393665366235663331333233343337"
    __slots__ = ()
Type_t2p_rt_node_events_ts_Link_1247____af1c3d8b34._empty_0 = Type_t2p_rt_node_events_ts_Link_1247____af1c3d8b34(0, ())
