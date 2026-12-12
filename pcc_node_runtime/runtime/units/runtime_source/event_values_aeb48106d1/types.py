# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_event_values_ts_EventView_1443____937bed34fb(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663635373636353665373435663736363136633735363537333566373437335f7334353736363536653734353636393635373735663331333433343333"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(0)

    @property
    def _slot_event_b8e1f80bd7(self):
        return self._cell(1)

    @property
    def _slot_data_3a6eb0790f(self):
        return self._cell(2)

    @property
    def _slot_origin_181fdd46fc(self):
        return self._cell(3)

    @property
    def _slot_lastEventId_6414d30ff1(self):
        return self._cell(4)

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(5)

    @property
    def _slot_ports_87afb3f7f3(self):
        return self._cell(6)

    @property
    def _slot_trusted_a9a089195c(self):
        return self._cell(7)
