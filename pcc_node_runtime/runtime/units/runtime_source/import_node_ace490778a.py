# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_import_node_ts_NodeJob_764____20085083e2(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363936643730366637323734356636653666363436353566373437335f7334653666363436353461366636323566333733363334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_module_120970d812(self):
        return self._cell(0)

    @property
    def _slot_modulePromise_6d956f8acf(self):
        return self._cell(1)

    @property
    def _slot_linked_2272bea616(self):
        return self._cell(2)

    @property
    def _slot_dependencies_2188dfc2d8(self):
        return self._cell(3)

    @property
    def _slot_hasInstantiation_340f958538(self):
        return self._cell(4)

    @property
    def _slot_instantiated_a710d83d89(self):
        return self._cell(5)

class Type_t2p_rt_import_node_ts_JobResult_930____4dd4a4f22b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363936643730366637323734356636653666363436353566373437335f733461366636323532363537333735366337343566333933333330"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_jobs_5d9a17cb70(self):
        return self._cell(0)

class Type_t2p_rt_import_node_ts_Pending_970____b3da9346d5(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566363936643730366637323734356636653666363436353566373437335f7335303635366536343639366536373566333933373330"
    __slots__ = ()

    def __init__(self, field0):
        self._fields = [field0]
        self._addressed = 0

    @property
    def _slot_count_6c35493a2b(self):
        return self._cell(0)

_linked_fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee = False
def fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee(state, local_t2p_l14300_60e974d044_0) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee"
    global _linked_fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee = True
    with state._heap.frame(state, (local_t2p_l14300_60e974d044_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14300_60e974d044_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l14301_10aeac050f_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l14301_10aeac050f_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_6, value_9, value_17)
                _roots.operands[-1].append(value_18)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_reject_1187____039db3c86a = False
def fn_t2p_rt_import_node_ts_reject_1187____039db3c86a(state, local_t2p_l14302_6aba91ec07_0, local_t2p_l14303_188b3a781b_1) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_reject_1187____039db3c86a"
    global _linked_fn_t2p_rt_import_node_ts_reject_1187____039db3c86a, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_import_node_ts_reject_1187____039db3c86a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_import_node_ts_reject_1187____039db3c86a = True
    with state._heap.frame(state, (local_t2p_l14302_6aba91ec07_0, local_t2p_l14303_188b3a781b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14302_6aba91ec07_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[2].get() if value_4._addressed & (1 << 2) else value_4._fields[2])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l14303_188b3a781b_1.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l14304_1e71c09be1_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l14304_1e71c09be1_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_10, value_18)
                _roots.operands[-1].append(value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_resolved_1292____7f20f8f17d = False
def fn_t2p_rt_import_node_ts_resolved_1292____7f20f8f17d(state):
    "Generated function: fn_t2p_rt_import_node_ts_resolved_1292____7f20f8f17d"
    global _linked_fn_t2p_rt_import_node_ts_resolved_1292____7f20f8f17d, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_import_node_ts_resolved_1292____7f20f8f17d:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_import_node_ts_resolved_1292____7f20f8f17d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_1)
                local_t2p_l14305_cec815ac6b_1 = _roots.bind(_Cell(value_1))
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14305_cec815ac6b_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee(state, value_4)
            try:
                value_6 = local_t2p_l14305_cec815ac6b_1.get()
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[0].append(value_9)
                return value_9
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_onRejected_1394____b5f6babcc8 = False
def fn_t2p_rt_import_node_ts_onRejected_1394____b5f6babcc8(state, local_t2p_l14306_94cec0a52e_0):
    "Generated function: fn_t2p_rt_import_node_ts_onRejected_1394____b5f6babcc8"
    global _linked_fn_t2p_rt_import_node_ts_onRejected_1394____b5f6babcc8, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_import_node_ts_onRejected_1394____b5f6babcc8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_import_node_ts_onRejected_1394____b5f6babcc8 = True
    with state._heap.frame(state, (local_t2p_l14306_94cec0a52e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(1.0)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l14306_94cec0a52e_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_1477_ae368d57e0(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_7 = capture0.get()
                        value_8 = _Cell(value_7)
                        return value_6(value_8)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_1477_ae368d57e0, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_1477_ae368d57e0), (state, capture0,))
                value_9 = _roots.keep(value_6(value_5))
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_2, value_3, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_stepCallback_1575__c357328249 = False
def fn_t2p_rt_import_node_ts_stepCallback_1575__c357328249(state, local_t2p_l14307_4889977d52_0, local_t2p_l14308_1ffd7fda73_1):
    "Generated function: fn_t2p_rt_import_node_ts_stepCallback_1575__c357328249"
    global _linked_fn_t2p_rt_import_node_ts_stepCallback_1575__c357328249, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_import_node_ts_stepCallback_1575__c357328249:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_import_node_ts_stepCallback_1575__c357328249 = True
    with state._heap.frame(state, (local_t2p_l14307_4889977d52_0, local_t2p_l14308_1ffd7fda73_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = _Cell("")
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(1.0)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l14307_4889977d52_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14308_1ffd7fda73_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                def value_9(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_1674_eab05a5723(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_10 = capture0.get()
                        value_11 = value_10.clone() if value_10 is not None else None
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_9(value_12, value_14)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_1674_eab05a5723, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_1674_eab05a5723), (state, capture0, capture1,))
                value_15 = _roots.keep(value_9(value_6, value_8))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_3, value_4, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82 = False
def fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82(state, local_t2p_l14309_d02487adcb_0, local_t2p_l14310_d8a1f74ab3_1, local_t2p_l14311_d6388a40ab_2) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82"
    global _linked_fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82, unit_14232b3dff1b
    if not _linked_fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        _linked_fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82 = True
    with state._heap.frame(state, (local_t2p_l14309_d02487adcb_0, local_t2p_l14310_d8a1f74ab3_1, local_t2p_l14311_d6388a40ab_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14309_d02487adcb_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14310_d8a1f74ab3_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l14311_d6388a40ab_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_import_node_ts_stepCallback_1575__c357328249(state, value_8, value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l14311_d6388a40ab_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_import_node_ts_onRejected_1394____b5f6babcc8(state, value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_14232b3dff1b.fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5(state, value_6, value_12, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_returnPromise_1972_53b6daca59 = False
def fn_t2p_rt_import_node_ts_returnPromise_1972_53b6daca59(state, local_t2p_l14312_b619392541_0, local_t2p_l14313_a6d0e4e4f0_1) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_returnPromise_1972_53b6daca59"
    global _linked_fn_t2p_rt_import_node_ts_returnPromise_1972_53b6daca59, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_import_node_ts_returnPromise_1972_53b6daca59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_import_node_ts_returnPromise_1972_53b6daca59 = True
    with state._heap.frame(state, (local_t2p_l14312_b619392541_0, local_t2p_l14313_a6d0e4e4f0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14312_b619392541_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[1].get() if value_4._addressed & (1 << 1) else value_4._fields[1])
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l14313_a6d0e4e4f0_1.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l14314_5f75f44fd7_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l14314_5f75f44fd7_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_10, value_18)
                _roots.operands[-1].append(value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_allReady_2241____fffdc826df = False
def fn_t2p_rt_import_node_ts_allReady_2241____fffdc826df(state, local_t2p_l14315_8f71ebbb67_0):
    "Generated function: fn_t2p_rt_import_node_ts_allReady_2241____fffdc826df"
    global _linked_fn_t2p_rt_import_node_ts_allReady_2241____fffdc826df, unit_1939b7e81368, unit_d6b98c02d7a7, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_import_node_ts_allReady_2241____fffdc826df:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_import_node_ts_allReady_2241____fffdc826df = True
    with state._heap.frame(state, (local_t2p_l14315_8f71ebbb67_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l14316_d131eaabf5_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_4 = local_t2p_l14315_8f71ebbb67_0.get()
                        if value_4 is None:
                            raise PortableFault(1, None)
                        value_5 = value_4.get()
                        value_6 = len(value_5.cells)
                        value_7 = int(value_6) & ((1 << 64) - 1)
                        value_8 = float(value_7)
                        value_9 = Type_t2p_rt_import_node_ts_Pending_970____b3da9346d5(value_8)
                        local_t2p_l14317_6ac1969489_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l14317_6ac1969489_9)
                    value_12 = _roots.keep(value_11)
                local_t2p_l14318_93a56944d0_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                value_14 = local_t2p_l14318_93a56944d0_12.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                value_17 = value_16 == 0.0
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l14316_d131eaabf5_2.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee(state, value_19)
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = _Cell("")
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(1.0)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l14316_d131eaabf5_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l14318_93a56944d0_12.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2, argument3):
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_2436_d6dd16ce48(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_2436_d6dd16ce48, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_2436_d6dd16ce48), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_21, value_22, value_33)
                _roots.operands[-1].append(value_34)
                local_t2p_l14319_c59d331336_34 = _roots.bind(_Cell(value_34))
            with _roots.heap.statement_context:
                value_36 = local_t2p_l14316_d131eaabf5_2.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = fn_t2p_rt_import_node_ts_onRejected_1394____b5f6babcc8(state, value_37)
                _roots.operands[-1].append(value_38)
                local_t2p_l14320_7214851d5f_38 = _roots.bind(_Cell(value_38))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14321_2824b3f3ef_39 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_41 = local_t2p_l14321_2824b3f3ef_39
                            value_42 = local_t2p_l14315_8f71ebbb67_0.get()
                            if value_42 is None:
                                raise PortableFault(1, None)
                            value_43 = value_42.get()
                            value_44 = len(value_43.cells)
                            value_45 = int(value_44) & ((1 << 64) - 1)
                            value_46 = float(value_45)
                            value_47 = value_41 < value_46
                            value_48 = value_47
                        finally:
                            _roots.heap.poll()
                        if not value_48:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_49 = local_t2p_l14315_8f71ebbb67_0.get()
                                _roots.operands[-1].append(value_49)
                                if value_49 is None:
                                    raise PortableFault(1, None)
                                value_50 = value_49.get()
                                _roots.operands[-1].append(value_50)
                                value_51 = local_t2p_l14321_2824b3f3ef_39
                                value_52 = _roots.keep(value_51)
                                if math.isnan(value_52):
                                    value_52 = 0
                                elif math.isinf(value_52):
                                    value_52 = ((1 << 64) - 1) if value_52 > 0 else 0
                                else:
                                    value_52 = int(value_52)
                                value_53 = int(value_52) & ((1 << 64) - 1)
                                if value_53 < 0 or value_53 >= len(value_50.cells):
                                    raise PortableFault(1, None)
                                value_54 = value_50.cells[value_53].get()
                                _roots.operands[-1].append(value_54)
                                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = local_t2p_l14319_c59d331336_34.get()
                                _roots.operands[-1].append(value_57)
                                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                _roots.operands[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _roots.operands[-1].append(value_59)
                                value_60 = local_t2p_l14320_7214851d5f_38.get()
                                _roots.operands[-1].append(value_60)
                                value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                                _roots.operands[-1].append(value_61)
                                value_62 = _Cell(value_61)
                                _roots.operands[-1].append(value_62)
                                value_63 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_1bcc4940ce(state, value_56, value_59, value_62)
                                _roots.operands[-1].append(value_63)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_64 = local_t2p_l14321_2824b3f3ef_39
                                value_65 = value_64 + 1.0
                                local_t2p_l14321_2824b3f3ef_39 = value_65
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_66 = local_t2p_l14316_d131eaabf5_2.get()
                if value_66 is None:
                    raise PortableFault(1, None)
                value_67 = value_66.get()
                value_68 = (value_67._fields[0].get() if value_67._addressed & (1 << 0) else value_67._fields[0])
                value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                _roots.operands[0].append(value_69)
                return value_69
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_getJob_2847____c42d2a5907 = False
def fn_t2p_rt_import_node_ts_getJob_2847____c42d2a5907(state, local_t2p_l14322_e58b6cc23f_0, local_t2p_l14323_86bf643529_1):
    "Generated function: fn_t2p_rt_import_node_ts_getJob_2847____c42d2a5907"
    global _linked_fn_t2p_rt_import_node_ts_getJob_2847____c42d2a5907, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_import_node_ts_getJob_2847____c42d2a5907:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_import_node_ts_getJob_2847____c42d2a5907 = True
    with state._heap.frame(state, (local_t2p_l14322_e58b6cc23f_0, local_t2p_l14323_86bf643529_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l14324_724569df9f_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14322_e58b6cc23f_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l14323_86bf643529_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l14324_724569df9f_3.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_2948_ff2e91420e(state, capture0, capture1, capture2)
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture2.get()
                        value_20 = _Cell(value_19)
                        return value_14(value_16, value_18, value_20)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_2948_ff2e91420e, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_2948_ff2e91420e), (state, capture0, capture1, capture2,))
                value_21 = _roots.keep(value_14(value_9, value_11, value_13))
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l14324_724569df9f_3.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82(state, value_7, value_22, value_24)
            try:
                value_26 = local_t2p_l14324_724569df9f_3.get()
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = (value_27._fields[0].get() if value_27._addressed & (1 << 0) else value_27._fields[0])
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_jobFor_3043____6cb066bc02 = False
def fn_t2p_rt_import_node_ts_jobFor_3043____6cb066bc02(state, local_t2p_l14325_1b1cd61695_0):
    "Generated function: fn_t2p_rt_import_node_ts_jobFor_3043____6cb066bc02"
    global _linked_fn_t2p_rt_import_node_ts_jobFor_3043____6cb066bc02, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_import_node_ts_jobFor_3043____6cb066bc02:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_import_node_ts_jobFor_3043____6cb066bc02 = True
    with state._heap.frame(state, (local_t2p_l14325_1b1cd61695_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14326_c41e798d4c_1 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l14326_c41e798d4c_1
                            value_4 = state.global_t2p_rt_import_node_ts_jobs_1029____4588f178f4.get()
                            if value_4 is None:
                                raise PortableFault(1, None)
                            value_5 = value_4.get()
                            value_6 = len(value_5.cells)
                            value_7 = int(value_6) & ((1 << 64) - 1)
                            value_8 = float(value_7)
                            value_9 = value_3 < value_8
                            value_10 = value_9
                        finally:
                            _roots.heap.poll()
                        if not value_10:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_11 = state.global_t2p_rt_import_node_ts_jobs_1029____4588f178f4.get()
                                _roots.operands[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _roots.operands[-1].append(value_12)
                                value_13 = local_t2p_l14326_c41e798d4c_1
                                value_14 = _roots.keep(value_13)
                                if math.isnan(value_14):
                                    value_14 = 0
                                elif math.isinf(value_14):
                                    value_14 = ((1 << 64) - 1) if value_14 > 0 else 0
                                else:
                                    value_14 = int(value_14)
                                value_15 = int(value_14) & ((1 << 64) - 1)
                                if value_15 < 0 or value_15 >= len(value_12.cells):
                                    raise PortableFault(1, None)
                                value_16 = value_12.cells[value_15].get()
                                _roots.operands[-1].append(value_16)
                                if value_16 is None:
                                    raise PortableFault(1, None)
                                value_17 = value_16.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = (value_17._fields[0].get() if value_17._addressed & (1 << 0) else value_17._fields[0])
                                _roots.operands[-1].append(value_18)
                                value_19 = local_t2p_l14325_1b1cd61695_0.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = _reference_identity(value_18) == _reference_identity(value_19)
                                if value_20:
                                    try:
                                        value_21 = state.global_t2p_rt_import_node_ts_jobs_1029____4588f178f4.get()
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        value_23 = local_t2p_l14326_c41e798d4c_1
                                        value_24 = value_23
                                        if math.isnan(value_24):
                                            value_24 = 0
                                        elif math.isinf(value_24):
                                            value_24 = ((1 << 64) - 1) if value_24 > 0 else 0
                                        else:
                                            value_24 = int(value_24)
                                        value_25 = int(value_24) & ((1 << 64) - 1)
                                        if value_25 < 0 or value_25 >= len(value_22.cells):
                                            raise PortableFault(1, None)
                                        value_26 = value_22.cells[value_25].get()
                                        _roots.operands[0].append(value_26)
                                        return value_26
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_27 = local_t2p_l14326_c41e798d4c_1
                                value_28 = value_27 + 1.0
                                local_t2p_l14326_c41e798d4c_1 = value_28
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_29 = local_t2p_l14325_1b1cd61695_0.get()
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                value_31 = (value_30._fields[13].get() if value_30._addressed & (1 << 13) else value_30._fields[13])
                value_32 = value_31 == 2.0
                value_33 = value_32
                if not value_32:
                    value_34 = local_t2p_l14325_1b1cd61695_0.get()
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    value_36 = (value_35._fields[13].get() if value_35._addressed & (1 << 13) else value_35._fields[13])
                    value_37 = value_36 == 3.0
                    value_33 = value_37
                local_t2p_l14327_04dea8bc83_37 = value_33
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_39 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_39)
                local_t2p_l14328_d74bde0662_39 = _roots.bind(_Cell(value_39))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_41 = local_t2p_l14325_1b1cd61695_0.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = fn_t2p_rt_import_node_ts_resolved_1292____7f20f8f17d(state)
                        _roots.operands[-1].append(value_42)
                        value_43 = local_t2p_l14328_d74bde0662_39.get()
                        _roots.operands[-1].append(value_43)
                        with _roots.heap.scope_context:
                            try:
                                value_44 = _Vector([], 0)
                                local_t2p_l14329_17acf4cc67_44 = _roots.bind(_Cell(value_44))
                            finally:
                                _roots.heap.poll()
                            value_46 = _roots.keep(local_t2p_l14329_17acf4cc67_44)
                            value_47 = _roots.keep(value_46)
                        value_48 = local_t2p_l14327_04dea8bc83_37
                        value_49 = state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                        _roots.operands[-1].append(value_50)
                        value_51 = _roots.keep(Type_t2p_rt_import_node_ts_NodeJob_764____20085083e2(value_41, value_42, value_43, value_47, value_48, value_50))
                        local_t2p_l14330_d3cb3aecd2_51 = _roots.bind(_Cell(value_51))
                    value_53 = _roots.keep(local_t2p_l14330_d3cb3aecd2_51)
                    value_54 = _roots.keep(value_53)
                local_t2p_l14331_46a27b663f_54 = _roots.bind(_Cell(value_54))
            with _roots.heap.statement_context:
                value_56 = state.global_t2p_rt_import_node_ts_jobs_1029____4588f178f4.get()
                _roots.operands[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l14331_46a27b663f_54.get()
                _roots.operands[-1].append(value_58)
                value_59 = _roots.keep(value_57.capacity)
                try:
                    value_57.cells.append(_Cell(value_58))
                    value_60 = _roots.keep(len(value_57.cells))
                    value_57.capacity = value_59 if value_60 <= value_59 else max(value_60, max(1, value_59 * 2))
                    if value_57.capacity != value_59:
                        value_57.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_61 = local_t2p_l14327_04dea8bc83_37
                if value_61:
                    with _roots.heap.statement_context:
                        value_62 = local_t2p_l14328_d74bde0662_39.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee(state, value_63)
                    with _roots.heap.statement_context:
                        value_65 = _roots.keep(None)
                        try:
                            value_67 = local_t2p_l14331_46a27b663f_54.get()
                            _roots.operands[-1].append(value_67)
                            if value_67 is None:
                                raise PortableFault(1, None)
                            value_68 = value_67.get()
                            _roots.operands[-1].append(value_68)
                            value_66 = value_68
                        except PortableFault as value_69:
                            value_65 = value_69
                            value_66 = None
                        value_70 = fn_t2p_rt_import_node_ts_resolved_1292____7f20f8f17d(state)
                        _roots.operands[-1].append(value_70)
                        if value_65 is not None:
                            raise value_65
                        value_66._cell(5).value = _storage._store_37f69ecb266d05(value_66._cell(5).value, value_70)
                else:
                    with _roots.heap.statement_context:
                        value_71 = local_t2p_l14331_46a27b663f_54.get()
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = fn_t2p_rt_import_node_ts_linkJob_3613____5e2d0c020c(state, value_72)
            try:
                value_74 = local_t2p_l14331_46a27b663f_54.get()
                _roots.operands[0].append(value_74)
                return value_74
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_import_node_ts_linkJob_3613____5e2d0c020c(state, local_t2p_l14332_83c1ab69d1_0) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_linkJob_3613____5e2d0c020c"
    with state._heap.frame(state, (local_t2p_l14332_83c1ab69d1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14332_83c1ab69d1_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[1].get() if value_3._addressed & (1 << 1) else value_3._fields[1])
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14332_83c1ab69d1_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                def value_9(capture0):
                    def invoke():
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_3669_e27f2e0b15(state, capture0)
                    def clone():
                        value_10 = capture0.get()
                        value_11 = _Cell(value_10)
                        return value_9(value_11)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_3669_e27f2e0b15, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_3669_e27f2e0b15), (state, capture0,))
                value_12 = _roots.keep(value_9(value_8))
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l14332_83c1ab69d1_0.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[2].get() if value_15._addressed & (1 << 2) else value_15._fields[2])
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82(state, value_6, value_13, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_addGraph_4354____ded67d7104 = False
def fn_t2p_rt_import_node_ts_addGraph_4354____ded67d7104(state, local_t2p_l14333_76582d899f_0, local_t2p_l14334_debbbe14d5_1):
    "Generated function: fn_t2p_rt_import_node_ts_addGraph_4354____ded67d7104"
    global _linked_fn_t2p_rt_import_node_ts_addGraph_4354____ded67d7104, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_import_node_ts_addGraph_4354____ded67d7104:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_import_node_ts_addGraph_4354____ded67d7104 = True
    with state._heap.frame(state, (local_t2p_l14333_76582d899f_0, local_t2p_l14334_debbbe14d5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l14335_8a0ab00691_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14336_9951587c13_4 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_6 = local_t2p_l14336_9951587c13_4
                            value_7 = local_t2p_l14334_debbbe14d5_1.get()
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.get()
                            value_9 = len(value_8.cells)
                            value_10 = int(value_9) & ((1 << 64) - 1)
                            value_11 = float(value_10)
                            value_12 = value_6 < value_11
                            value_13 = value_12
                        finally:
                            _roots.heap.poll()
                        if not value_13:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l14334_debbbe14d5_1.get()
                                _roots.operands[-1].append(value_14)
                                if value_14 is None:
                                    raise PortableFault(1, None)
                                value_15 = value_14.get()
                                _roots.operands[-1].append(value_15)
                                value_16 = local_t2p_l14336_9951587c13_4
                                value_17 = _roots.keep(value_16)
                                if math.isnan(value_17):
                                    value_17 = 0
                                elif math.isinf(value_17):
                                    value_17 = ((1 << 64) - 1) if value_17 > 0 else 0
                                else:
                                    value_17 = int(value_17)
                                value_18 = int(value_17) & ((1 << 64) - 1)
                                if value_18 < 0 or value_18 >= len(value_15.cells):
                                    raise PortableFault(1, None)
                                value_19 = value_15.cells[value_18].get()
                                _roots.operands[-1].append(value_19)
                                value_20 = local_t2p_l14333_76582d899f_0.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _reference_identity(value_19) == _reference_identity(value_20)
                                if value_21:
                                    with _roots.heap.statement_context:
                                        value_22 = local_t2p_l14335_8a0ab00691_3.get()
                                        _roots.operands[-1].append(value_22)
                                        value_23 = _Cell(value_22)
                                        _roots.operands[-1].append(value_23)
                                        value_24 = fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee(state, value_23)
                                    try:
                                        value_25 = local_t2p_l14335_8a0ab00691_3.get()
                                        if value_25 is None:
                                            raise PortableFault(1, None)
                                        value_26 = value_25.get()
                                        value_27 = (value_26._fields[0].get() if value_26._addressed & (1 << 0) else value_26._fields[0])
                                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                        _roots.operands[0].append(value_28)
                                        return value_28
                                    finally:
                                        _roots.heap.poll()
                                else:
                                    pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_29 = local_t2p_l14336_9951587c13_4
                                value_30 = value_29 + 1.0
                                local_t2p_l14336_9951587c13_4 = value_30
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_31 = local_t2p_l14334_debbbe14d5_1.get()
                _roots.operands[-1].append(value_31)
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l14333_76582d899f_0.get()
                _roots.operands[-1].append(value_33)
                value_34 = _roots.keep(value_32.capacity)
                try:
                    value_32.cells.append(_Cell(value_33))
                    value_35 = _roots.keep(len(value_32.cells))
                    value_32.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                    if value_32.capacity != value_34:
                        value_32.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l14333_76582d899f_0.get()
                _roots.operands[-1].append(value_36)
                if value_36 is None:
                    raise PortableFault(1, None)
                value_37 = value_36.get()
                _roots.operands[-1].append(value_37)
                value_38 = (value_37._fields[2].get() if value_37._addressed & (1 << 2) else value_37._fields[2])
                _roots.operands[-1].append(value_38)
                if value_38 is None:
                    raise PortableFault(1, None)
                value_39 = value_38.get()
                _roots.operands[-1].append(value_39)
                value_40 = (value_39._fields[0].get() if value_39._addressed & (1 << 0) else value_39._fields[0])
                _roots.operands[-1].append(value_40)
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l14333_76582d899f_0.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l14334_debbbe14d5_1.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l14335_8a0ab00691_3.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                def value_49(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_4582_7ec30b9449(state, capture0, capture1, capture2)
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture2.get()
                        value_55 = _Cell(value_54)
                        return value_49(value_51, value_53, value_55)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_4582_7ec30b9449, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_4582_7ec30b9449), (state, capture0, capture1, capture2,))
                value_56 = _roots.keep(value_49(value_44, value_46, value_48))
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l14335_8a0ab00691_3.get()
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82(state, value_42, value_57, value_59)
            try:
                value_61 = local_t2p_l14335_8a0ab00691_3.get()
                if value_61 is None:
                    raise PortableFault(1, None)
                value_62 = value_61.get()
                value_63 = (value_62._fields[0].get() if value_62._addressed & (1 << 0) else value_62._fields[0])
                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                _roots.operands[0].append(value_64)
                return value_64
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_instantiate_4801___d0137fd20f = False
def fn_t2p_rt_import_node_ts_instantiate_4801___d0137fd20f(state, local_t2p_l14337_b719ff2c23_0):
    "Generated function: fn_t2p_rt_import_node_ts_instantiate_4801___d0137fd20f"
    global _linked_fn_t2p_rt_import_node_ts_instantiate_4801___d0137fd20f, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_import_node_ts_instantiate_4801___d0137fd20f:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_import_node_ts_instantiate_4801___d0137fd20f = True
    with state._heap.frame(state, (local_t2p_l14337_b719ff2c23_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14337_b719ff2c23_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[4].get() if value_3._addressed & (1 << 4) else value_3._fields[4])
                if value_4:
                    try:
                        value_5 = local_t2p_l14337_b719ff2c23_0.get()
                        if value_5 is None:
                            raise PortableFault(1, None)
                        value_6 = value_5.get()
                        value_7 = (value_6._fields[5].get() if value_6._addressed & (1 << 5) else value_6._fields[5])
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[0].append(value_8)
                        return value_8
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_9 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_9)
                local_t2p_l14338_1e827078ff_9 = _roots.bind(_Cell(value_9))
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l14337_b719ff2c23_0.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                if value_11 is not None:
                    raise value_11
                value_12._cell(4).value = True
            finally:
                _roots.heap.poll()
            try:
                value_16 = None
                try:
                    value_18 = local_t2p_l14337_b719ff2c23_0.get()
                    if value_18 is None:
                        raise PortableFault(1, None)
                    value_19 = value_18.get()
                    value_17 = value_19
                except PortableFault as value_20:
                    value_16 = value_20
                    value_17 = None
                value_21 = local_t2p_l14338_1e827078ff_9.get()
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                value_23 = (value_22._fields[0].get() if value_22._addressed & (1 << 0) else value_22._fields[0])
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                if value_16 is not None:
                    raise value_16
                value_17._cell(5).value = _storage._store_37f69ecb266d05(value_17._cell(5).value, value_24)
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_25 = _Vector([], 0)
                        local_t2p_l14339_0a4af2be98_25 = _roots.bind(_Cell(value_25))
                    finally:
                        _roots.heap.poll()
                    value_27 = _roots.keep(local_t2p_l14339_0a4af2be98_25)
                    value_28 = _roots.keep(value_27)
                local_t2p_l14340_6bf3fcca9c_28 = _roots.bind(_Cell(value_28))
            with _roots.heap.statement_context:
                value_30 = local_t2p_l14337_b719ff2c23_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l14340_6bf3fcca9c_28.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = fn_t2p_rt_import_node_ts_addGraph_4354____ded67d7104(state, value_31, value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l14337_b719ff2c23_0.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l14338_1e827078ff_9.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l14340_6bf3fcca9c_28.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                def value_42(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_5041_39b6776551(state, capture0, capture1, capture2)
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture1.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture2.get()
                        value_48 = _Cell(value_47)
                        return value_42(value_44, value_46, value_48)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_5041_39b6776551, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_5041_39b6776551), (state, capture0, capture1, capture2,))
                value_49 = _roots.keep(value_42(value_37, value_39, value_41))
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l14338_1e827078ff_9.get()
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82(state, value_35, value_50, value_52)
            try:
                value_54 = local_t2p_l14338_1e827078ff_9.get()
                if value_54 is None:
                    raise PortableFault(1, None)
                value_55 = value_54.get()
                value_56 = (value_55._fields[0].get() if value_55._addressed & (1 << 0) else value_55._fields[0])
                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                _roots.operands[0].append(value_57)
                return value_57
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_runJob_5345____fc0c26f599 = False
def fn_t2p_rt_import_node_ts_runJob_5345____fc0c26f599(state, local_t2p_l14341_b9d4dab057_0):
    "Generated function: fn_t2p_rt_import_node_ts_runJob_5345____fc0c26f599"
    global _linked_fn_t2p_rt_import_node_ts_runJob_5345____fc0c26f599, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_import_node_ts_runJob_5345____fc0c26f599:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_import_node_ts_runJob_5345____fc0c26f599 = True
    with state._heap.frame(state, (local_t2p_l14341_b9d4dab057_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l14342_355dc149e7_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14341_b9d4dab057_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_import_node_ts_instantiate_4801___d0137fd20f(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14341_b9d4dab057_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l14342_355dc149e7_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_5438_c34848cbbb(state, capture0, capture1)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        value_15 = capture1.get()
                        value_16 = _Cell(value_15)
                        return value_12(value_14, value_16)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_5438_c34848cbbb, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_5438_c34848cbbb), (state, capture0, capture1,))
                value_17 = _roots.keep(value_12(value_9, value_11))
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l14342_355dc149e7_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82(state, value_7, value_18, value_20)
            try:
                value_22 = local_t2p_l14342_355dc149e7_2.get()
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                value_24 = (value_23._fields[0].get() if value_23._addressed & (1 << 0) else value_23._fields[0])
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[0].append(value_25)
                return value_25
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_importCallback_573_1450b8a8d3 = False
def fn_t2p_rt_import_node_ts_importCallback_573_1450b8a8d3(state, local_t2p_l14343_ded54ed28e_0):
    "Generated function: fn_t2p_rt_import_node_ts_importCallback_573_1450b8a8d3"
    global _linked_fn_t2p_rt_import_node_ts_importCallback_573_1450b8a8d3, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_import_node_ts_importCallback_573_1450b8a8d3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_import_node_ts_importCallback_573_1450b8a8d3 = True
    with state._heap.frame(state, (local_t2p_l14343_ded54ed28e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l14344_5d1117586b_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_4 = _Vector([], 0)
                                local_t2p_l14345_81ffc8e8ac_4 = _roots.bind(_Cell(value_4))
                            finally:
                                _roots.heap.poll()
                            value_6 = _roots.keep(local_t2p_l14345_81ffc8e8ac_4)
                            value_7 = _roots.keep(value_6)
                        value_8 = _roots.keep(Type_t2p_rt_import_node_ts_JobResult_930____4dd4a4f22b(value_7))
                        local_t2p_l14346_c07781ba63_8 = _roots.bind(_Cell(value_8))
                    value_10 = _roots.keep(local_t2p_l14346_c07781ba63_8)
                    value_11 = _roots.keep(value_10)
                local_t2p_l14347_d94bb0c1f4_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l14343_ded54ed28e_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l14347_d94bb0c1f4_11.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = fn_t2p_rt_import_node_ts_getJob_2847____c42d2a5907(state, value_14, value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l14344_5d1117586b_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l14347_d94bb0c1f4_11.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_5884_17390467f5(state, capture0, capture1)
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _Cell(value_26)
                        return value_23(value_25, value_27)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_5884_17390467f5, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_5884_17390467f5), (state, capture0, capture1,))
                value_28 = _roots.keep(value_23(value_20, value_22))
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l14344_5d1117586b_2.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82(state, value_18, value_29, value_31)
            try:
                value_33 = local_t2p_l14344_5d1117586b_2.get()
                if value_33 is None:
                    raise PortableFault(1, None)
                value_34 = value_33.get()
                value_35 = (value_34._fields[0].get() if value_34._addressed & (1 << 0) else value_34._fields[0])
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _roots.operands[0].append(value_36)
                return value_36
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_jsNodeDefaultImpor_9eecce1603 = False
def fn_t2p_rt_import_node_ts_jsNodeDefaultImpor_9eecce1603(state, local_t2p_l14348_282d9cb769_0, local_t2p_l14349_8d3005a09f_1, local_t2p_l14350_3c8469e9fa_2) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_jsNodeDefaultImpor_9eecce1603"
    global _linked_fn_t2p_rt_import_node_ts_jsNodeDefaultImpor_9eecce1603, unit_4d89f1d7a209, unit_73e301235121, unit_c2ac3f5fb2c9, unit_d6b98c02d7a7, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_import_node_ts_jsNodeDefaultImpor_9eecce1603:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import core_ff9330b8ec as unit_c2ac3f5fb2c9
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_import_node_ts_jsNodeDefaultImpor_9eecce1603 = True
    with state._heap.frame(state, (local_t2p_l14348_282d9cb769_0, local_t2p_l14349_8d3005a09f_1, local_t2p_l14350_3c8469e9fa_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14349_8d3005a09f_1.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[1].get() if value_5._addressed & (1 << 1) else value_5._fields[1])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = _roots.keep(len(value_7.cells))
                value_9 = int(value_8) & ((1 << 64) - 1)
                value_10 = float(value_9)
                value_11 = value_10 != 0.0
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("t2p: Node import attributes need provider format validation")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _roots.operands[-1].append(value_13)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = state.global_t2p_rt_core_ts_objectPrototype_13686____53729197ab.get()
                _roots.operands[-1].append(value_14)
                value_15 = value_14
                _roots.operands[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(6, (value_15,))
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("then")
                _roots.operands[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsHasProperty_88222____e10bff1038(state, value_17, value_18)
                if value_19:
                    with _roots.heap.statement_context:
                        value_20 = _Cell("t2p: Node module private promise transport needs the source prototype protocol")
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_20)
                        _roots.operands[-1].append(value_21)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_22 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_22)
                local_t2p_l14351_6040464bf4_22 = _roots.bind(_Cell(value_22))
            with _roots.heap.statement_context:
                value_24 = local_t2p_l14351_6040464bf4_22.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l14348_282d9cb769_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = fn_t2p_rt_import_node_ts_importCallback_573_1450b8a8d3(state, value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = fn_t2p_rt_import_node_ts_returnPromise_1972_53b6daca59(state, value_25, value_29)
            with _roots.heap.statement_context:
                value_31 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_31)
                local_t2p_l14352_6c7474a629_31 = _roots.bind(_Cell(value_31))
            with _roots.heap.statement_context:
                value_33 = local_t2p_l14352_6c7474a629_31.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l14351_6040464bf4_22.get()
                _roots.operands[-1].append(value_35)
                if value_35 is None:
                    raise PortableFault(1, None)
                value_36 = value_35.get()
                _roots.operands[-1].append(value_36)
                value_37 = (value_36._fields[0].get() if value_36._addressed & (1 << 0) else value_36._fields[0])
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = fn_t2p_rt_import_node_ts_returnPromise_1972_53b6daca59(state, value_34, value_39)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l14350_3c8469e9fa_2.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l14352_6c7474a629_31.get()
                _roots.operands[-1].append(value_43)
                if value_43 is None:
                    raise PortableFault(1, None)
                value_44 = value_43.get()
                _roots.operands[-1].append(value_44)
                value_45 = (value_44._fields[0].get() if value_44._addressed & (1 << 0) else value_44._fields[0])
                _roots.operands[-1].append(value_45)
                value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = fn_t2p_rt_import_node_ts_returnPromise_1972_53b6daca59(state, value_42, value_47)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_t2p_static_fn_1477_ae368d57e0 = False
def fn_t2p_rt_import_node_ts_t2p_static_fn_1477_ae368d57e0(state, local_t2p_l14353_5b23fce4d7_0, local_t2p_l14354_7399d43443_1, local_t2p_l14355_d4a2e07921_2):
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_1477_ae368d57e0"
    global _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_1477_ae368d57e0, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_1477_ae368d57e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_1477_ae368d57e0 = True
    with state._heap.frame(state, (local_t2p_l14353_5b23fce4d7_0, local_t2p_l14354_7399d43443_1, local_t2p_l14355_d4a2e07921_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14353_5b23fce4d7_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l14355_d4a2e07921_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(0.0)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_import_node_ts_reject_1187____039db3c86a(state, value_5, value_10)
            try:
                value_12 = state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1.get()
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[0].append(value_13)
                return value_13
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_import_node_ts_t2p_static_fn_1674_eab05a5723(state, local_t2p_l14356_a30577d10d_0, local_t2p_l14357_eea3259d1e_1, local_t2p_l14358_6ca44683e7_2, local_t2p_l14359_10b1227f8c_3):
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_1674_eab05a5723"
    with state._heap.frame(state, (local_t2p_l14356_a30577d10d_0, local_t2p_l14357_eea3259d1e_1, local_t2p_l14358_6ca44683e7_2, local_t2p_l14359_10b1227f8c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_7 = local_t2p_l14356_a30577d10d_0.get()
                            _roots.operands[-1].append(value_7)
                            if value_7 is None:
                                raise PortableFault(1, None)
                            value_8 = value_7.invoke()
                    except _Thrown as value_6:
                        if value_6.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l14360_10a48c6bdd_8 = _roots.bind(_Cell(value_6.value))
                                with _roots.heap.statement_context:
                                    value_10 = local_t2p_l14357_eea3259d1e_1.get()
                                    _roots.operands[-1].append(value_10)
                                    value_11 = _Cell(value_10)
                                    _roots.operands[-1].append(value_11)
                                    value_12 = local_t2p_l14360_10a48c6bdd_8.get()
                                    _roots.operands[-1].append(value_12)
                                    value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                                    _roots.operands[-1].append(value_13)
                                    value_14 = _Cell(value_13)
                                    _roots.operands[-1].append(value_14)
                                    value_15 = fn_t2p_rt_import_node_ts_reject_1187____039db3c86a(state, value_11, value_14)
                        else:
                            raise
                except BaseException as value_6:
                    value_5 = value_6
                if not isinstance(value_5, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_5):
                            pass
                    except BaseException as value_6:
                        value_5 = value_6
                if value_5 is not None:
                    raise value_5
            with _roots.heap.statement_context:
                value_16 = state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                raise _Return(value_17)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_import_node_ts_t2p_static_fn_2436_d6dd16ce48(state, local_t2p_l14361_e4ae609645_0, local_t2p_l14362_a389b01627_1, local_t2p_l14363_92bfca5de5_2, local_t2p_l14364_c00f4650e4_3):
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_2436_d6dd16ce48"
    with state._heap.frame(state, (local_t2p_l14361_e4ae609645_0, local_t2p_l14362_a389b01627_1, local_t2p_l14363_92bfca5de5_2, local_t2p_l14364_c00f4650e4_3,)) as _roots:
        try:
            try:
                value_5 = None
                try:
                    value_7 = local_t2p_l14362_a389b01627_1.get()
                    if value_7 is None:
                        raise PortableFault(1, None)
                    value_8 = value_7.get()
                    value_6 = value_8
                except PortableFault as value_9:
                    value_5 = value_9
                    value_6 = None
                value_10 = local_t2p_l14362_a389b01627_1.get()
                if value_10 is None:
                    raise PortableFault(1, None)
                value_11 = value_10.get()
                value_12 = (value_11._fields[0].get() if value_11._addressed & (1 << 0) else value_11._fields[0])
                value_13 = value_12 - 1.0
                if value_5 is not None:
                    raise value_5
                value_6._cell(0).value = value_13
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_14 = local_t2p_l14362_a389b01627_1.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[0].get() if value_15._addressed & (1 << 0) else value_15._fields[0])
                value_17 = value_16 == 0.0
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l14361_e4ae609645_0.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee(state, value_19)
                else:
                    pass
            try:
                value_21 = state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1.get()
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_import_node_ts_t2p_static_fn_2948_ff2e91420e(state, local_t2p_l14365_31e217d42a_0, local_t2p_l14366_90ca78afab_1, local_t2p_l14367_ba29a01fde_2) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_2948_ff2e91420e"
    with state._heap.frame(state, (local_t2p_l14365_31e217d42a_0, local_t2p_l14366_90ca78afab_1, local_t2p_l14367_ba29a01fde_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14366_90ca78afab_1.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14365_31e217d42a_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_import_node_ts_jobFor_3043____6cb066bc02(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _roots.keep(value_7.capacity)
                try:
                    value_7.cells.append(_Cell(value_10))
                    value_12 = _roots.keep(len(value_7.cells))
                    value_7.capacity = value_11 if value_12 <= value_11 else max(value_12, max(1, value_11 * 2))
                    if value_7.capacity != value_11:
                        value_7.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l14367_ba29a01fde_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee(state, value_14)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_import_node_ts_t2p_static_fn_3907_b2918aa0f9(state, local_t2p_l14368_967bf2f504_0, local_t2p_l14369_4ab2bafabb_1, local_t2p_l14370_c126c95f49_2, local_t2p_l14371_8996171a82_3):
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_3907_b2918aa0f9"
    with state._heap.frame(state, (local_t2p_l14368_967bf2f504_0, local_t2p_l14369_4ab2bafabb_1, local_t2p_l14370_c126c95f49_2, local_t2p_l14371_8996171a82_3,)) as _roots:
        try:
            try:
                value_5 = local_t2p_l14369_4ab2bafabb_1.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                value_9 = 0.0
                if math.isnan(value_9):
                    value_9 = 0
                elif math.isinf(value_9):
                    value_9 = ((1 << 64) - 1) if value_9 > 0 else 0
                else:
                    value_9 = int(value_9)
                value_10 = int(value_9) & ((1 << 64) - 1)
                if value_10 < 0 or value_10 >= len(value_8.cells):
                    raise PortableFault(1, None)
                value_11 = value_8.cells[value_10].get()
                local_t2p_l14372_ad2d00c065_11 = _roots.bind(_Cell(value_11))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_13 = local_t2p_l14368_967bf2f504_0.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[3].get() if value_14._addressed & (1 << 3) else value_14._fields[3])
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l14372_ad2d00c065_11.get()
                _roots.operands[-1].append(value_17)
                value_18 = _roots.keep(value_16.capacity)
                try:
                    value_16.cells.append(_Cell(value_17))
                    value_19 = _roots.keep(len(value_16.cells))
                    value_16.capacity = value_18 if value_19 <= value_18 else max(value_19, max(1, value_18 * 2))
                    if value_16.capacity != value_18:
                        value_16.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            try:
                value_20 = local_t2p_l14372_ad2d00c065_11.get()
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                value_22 = (value_21._fields[1].get() if value_21._addressed & (1 << 1) else value_21._fields[1])
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[0].append(value_23)
                return value_23
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_import_node_ts_t2p_static_fn_4146_1c3eeb9182(state, local_t2p_l14373_f79aef1ec4_0) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_4146_1c3eeb9182"
    with state._heap.frame(state, (local_t2p_l14373_f79aef1ec4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14373_f79aef1ec4_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[2].get() if value_3._addressed & (1 << 2) else value_3._fields[2])
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee(state, value_5)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_t2p_static_fn_3669_e27f2e0b15 = False
def fn_t2p_rt_import_node_ts_t2p_static_fn_3669_e27f2e0b15(state, local_t2p_l14374_ed4bb515a8_0) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_3669_e27f2e0b15"
    global _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_3669_e27f2e0b15, unit_1939b7e81368, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_3669_e27f2e0b15:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_3669_e27f2e0b15 = True
    with state._heap.frame(state, (local_t2p_l14374_ed4bb515a8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14374_ed4bb515a8_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[0].get() if value_3._addressed & (1 << 0) else value_3._fields[0])
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[3].get() if value_5._addressed & (1 << 3) else value_5._fields[3])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.invoke()
                _roots.operands[-1].append(value_7)
                local_t2p_l14375_725c354375_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l14376_49deb4746d_9 = _roots.bind(_Cell(value_9))
                    finally:
                        _roots.heap.poll()
                    value_11 = _roots.keep(local_t2p_l14376_49deb4746d_9)
                    value_12 = _roots.keep(value_11)
                local_t2p_l14377_9bbbce8b56_12 = _roots.bind(_Cell(value_12))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14378_ca8d31db3f_13 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_15 = local_t2p_l14378_ca8d31db3f_13
                            value_16 = local_t2p_l14375_725c354375_7.get()
                            if value_16 is None:
                                raise PortableFault(1, None)
                            value_17 = value_16.get()
                            value_18 = len(value_17.cells)
                            value_19 = int(value_18) & ((1 << 64) - 1)
                            value_20 = float(value_19)
                            value_21 = value_15 < value_20
                            value_22 = value_21
                        finally:
                            _roots.heap.poll()
                        if not value_22:
                            break
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_23():
                                                nonlocal local_t2p_l14378_ca8d31db3f_13
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_24 = _Vector([], 0)
                                                        local_t2p_l14379_c7e2078a45_24 = _roots.bind(_Cell(value_24))
                                                    finally:
                                                        _roots.heap.poll()
                                                    value_26 = _roots.keep(local_t2p_l14379_c7e2078a45_24)
                                                    value_27 = _roots.keep(value_26)
                                                return value_27
                                            value_28 = _roots.keep(value_23())
                                            value_29 = _roots.keep(Type_t2p_rt_import_node_ts_JobResult_930____4dd4a4f22b(value_28))
                                            local_t2p_l14380_09539a2491_29 = _roots.bind(_Cell(value_29))
                                        value_31 = _roots.keep(local_t2p_l14380_09539a2491_29)
                                        value_32 = _roots.keep(value_31)
                                    local_t2p_l14381_3fcb33020a_32 = _roots.bind(_Cell(value_32))
                                with _roots.heap.statement_context:
                                    value_34 = local_t2p_l14375_725c354375_7.get()
                                    _roots.operands[-1].append(value_34)
                                    if value_34 is None:
                                        raise PortableFault(1, None)
                                    value_35 = value_34.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = local_t2p_l14378_ca8d31db3f_13
                                    value_37 = _roots.keep(value_36)
                                    if math.isnan(value_37):
                                        value_37 = 0
                                    elif math.isinf(value_37):
                                        value_37 = ((1 << 64) - 1) if value_37 > 0 else 0
                                    else:
                                        value_37 = int(value_37)
                                    value_38 = int(value_37) & ((1 << 64) - 1)
                                    if value_38 < 0 or value_38 >= len(value_35.cells):
                                        raise PortableFault(1, None)
                                    value_39 = value_35.cells[value_38].get()
                                    _roots.operands[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _roots.operands[-1].append(value_40)
                                    value_41 = local_t2p_l14381_3fcb33020a_32.get()
                                    _roots.operands[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _roots.operands[-1].append(value_42)
                                    value_43 = fn_t2p_rt_import_node_ts_getJob_2847____c42d2a5907(state, value_40, value_42)
                                    _roots.operands[-1].append(value_43)
                                    local_t2p_l14382_0d5c550961_43 = _roots.bind(_Cell(value_43))
                                with _roots.heap.statement_context:
                                    value_45 = _Cell("")
                                    _roots.operands[-1].append(value_45)
                                    value_46 = _Cell(1.0)
                                    _roots.operands[-1].append(value_46)
                                    value_47 = local_t2p_l14374_ed4bb515a8_0.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = local_t2p_l14381_3fcb33020a_32.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    def value_51(capture0, capture1):
                                        def invoke(argument2, argument3):
                                            return fn_t2p_rt_import_node_ts_t2p_static_fn_3907_b2918aa0f9(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            value_52 = capture0.get()
                                            value_53 = _Cell(value_52)
                                            value_54 = capture1.get()
                                            value_55 = _Cell(value_54)
                                            return value_51(value_53, value_55)
                                        return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_3907_b2918aa0f9, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_3907_b2918aa0f9), (state, capture0, capture1,))
                                    value_56 = _roots.keep(value_51(value_48, value_50))
                                    value_57 = _Cell(value_56)
                                    _roots.operands[-1].append(value_57)
                                    value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_45, value_46, value_57)
                                    _roots.operands[-1].append(value_58)
                                    local_t2p_l14383_6b39aaca36_58 = _roots.bind(_Cell(value_58))
                                with _roots.heap.statement_context:
                                    value_60 = local_t2p_l14377_9bbbce8b56_12.get()
                                    _roots.operands[-1].append(value_60)
                                    if value_60 is None:
                                        raise PortableFault(1, None)
                                    value_61 = value_60.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = local_t2p_l14382_0d5c550961_43.get()
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = local_t2p_l14383_6b39aaca36_58.get()
                                    _roots.operands[-1].append(value_65)
                                    value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                                    _roots.operands[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1.get()
                                    _roots.operands[-1].append(value_68)
                                    value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _roots.operands[-1].append(value_70)
                                    value_71 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_1bcc4940ce(state, value_64, value_67, value_70)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = _roots.keep(value_61.capacity)
                                    try:
                                        value_61.cells.append(_Cell(value_71))
                                        value_73 = _roots.keep(len(value_61.cells))
                                        value_61.capacity = value_72 if value_73 <= value_72 else max(value_73, max(1, value_72 * 2))
                                        if value_61.capacity != value_72:
                                            value_61.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_74 = local_t2p_l14378_ca8d31db3f_13
                                value_75 = value_74 + 1.0
                                local_t2p_l14378_ca8d31db3f_13 = value_75
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_76 = local_t2p_l14377_9bbbce8b56_12.get()
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(value_76)
                _roots.operands[-1].append(value_77)
                value_78 = fn_t2p_rt_import_node_ts_allReady_2241____fffdc826df(state, value_77)
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = local_t2p_l14374_ed4bb515a8_0.get()
                _roots.operands[-1].append(value_80)
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                def value_82(capture0):
                    def invoke():
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_4146_1c3eeb9182(state, capture0)
                    def clone():
                        value_83 = capture0.get()
                        value_84 = _Cell(value_83)
                        return value_82(value_84)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_4146_1c3eeb9182, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_4146_1c3eeb9182), (state, capture0,))
                value_85 = _roots.keep(value_82(value_81))
                value_86 = _Cell(value_85)
                _roots.operands[-1].append(value_86)
                value_87 = local_t2p_l14374_ed4bb515a8_0.get()
                _roots.operands[-1].append(value_87)
                if value_87 is None:
                    raise PortableFault(1, None)
                value_88 = value_87.get()
                _roots.operands[-1].append(value_88)
                value_89 = (value_88._fields[2].get() if value_88._addressed & (1 << 2) else value_88._fields[2])
                _roots.operands[-1].append(value_89)
                value_90 = _Cell(value_89)
                _roots.operands[-1].append(value_90)
                value_91 = fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82(state, value_79, value_86, value_90)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_import_node_ts_t2p_static_fn_4582_7ec30b9449(state, local_t2p_l14384_1f900c2126_0, local_t2p_l14385_6e79054024_1, local_t2p_l14386_3f1964fc6a_2) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_4582_7ec30b9449"
    with state._heap.frame(state, (local_t2p_l14384_1f900c2126_0, local_t2p_l14385_6e79054024_1, local_t2p_l14386_3f1964fc6a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_4 = _Vector([], 0)
                        local_t2p_l14387_4cc7136a8e_4 = _roots.bind(_Cell(value_4))
                    finally:
                        _roots.heap.poll()
                    value_6 = _roots.keep(local_t2p_l14387_4cc7136a8e_4)
                    value_7 = _roots.keep(value_6)
                local_t2p_l14388_830f1229bf_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14389_b55f471bf9_8 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_10 = local_t2p_l14389_b55f471bf9_8
                            value_11 = local_t2p_l14384_1f900c2126_0.get()
                            if value_11 is None:
                                raise PortableFault(1, None)
                            value_12 = value_11.get()
                            value_13 = (value_12._fields[3].get() if value_12._addressed & (1 << 3) else value_12._fields[3])
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_10 < value_17
                            value_19 = value_18
                        finally:
                            _roots.heap.poll()
                        if not value_19:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_20 = local_t2p_l14388_830f1229bf_7.get()
                                _roots.operands[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = local_t2p_l14384_1f900c2126_0.get()
                                _roots.operands[-1].append(value_22)
                                if value_22 is None:
                                    raise PortableFault(1, None)
                                value_23 = value_22.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = (value_23._fields[3].get() if value_23._addressed & (1 << 3) else value_23._fields[3])
                                _roots.operands[-1].append(value_24)
                                if value_24 is None:
                                    raise PortableFault(1, None)
                                value_25 = value_24.get()
                                _roots.operands[-1].append(value_25)
                                value_26 = local_t2p_l14389_b55f471bf9_8
                                value_27 = _roots.keep(value_26)
                                if math.isnan(value_27):
                                    value_27 = 0
                                elif math.isinf(value_27):
                                    value_27 = ((1 << 64) - 1) if value_27 > 0 else 0
                                else:
                                    value_27 = int(value_27)
                                value_28 = int(value_27) & ((1 << 64) - 1)
                                if value_28 < 0 or value_28 >= len(value_25.cells):
                                    raise PortableFault(1, None)
                                value_29 = value_25.cells[value_28].get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _roots.operands[-1].append(value_30)
                                value_31 = local_t2p_l14385_6e79054024_1.get()
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = fn_t2p_rt_import_node_ts_addGraph_4354____ded67d7104(state, value_30, value_32)
                                _roots.operands[-1].append(value_33)
                                value_34 = _roots.keep(value_21.capacity)
                                try:
                                    value_21.cells.append(_Cell(value_33))
                                    value_35 = _roots.keep(len(value_21.cells))
                                    value_21.capacity = value_34 if value_35 <= value_34 else max(value_35, max(1, value_34 * 2))
                                    if value_21.capacity != value_34:
                                        value_21.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_36 = local_t2p_l14389_b55f471bf9_8
                                value_37 = value_36 + 1.0
                                local_t2p_l14389_b55f471bf9_8 = value_37
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_38 = local_t2p_l14386_3f1964fc6a_2.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = local_t2p_l14388_830f1229bf_7.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = fn_t2p_rt_import_node_ts_allReady_2241____fffdc826df(state, value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = fn_t2p_rt_import_node_ts_returnPromise_1972_53b6daca59(state, value_39, value_43)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5041_39b6776551 = False
def fn_t2p_rt_import_node_ts_t2p_static_fn_5041_39b6776551(state, local_t2p_l14390_77023c189c_0, local_t2p_l14391_c16ccb5e90_1, local_t2p_l14392_22b777bd61_2) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_5041_39b6776551"
    global _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5041_39b6776551, unit_5f1acd6a945c
    if not _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5041_39b6776551:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5041_39b6776551 = True
    with state._heap.frame(state, (local_t2p_l14390_77023c189c_0, local_t2p_l14391_c16ccb5e90_1, local_t2p_l14392_22b777bd61_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14390_77023c189c_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_7)
            with _roots.heap.statement_context:
                value_9 = fn_t2p_rt_import_node_ts_resolved_1292____7f20f8f17d(state)
                _roots.operands[-1].append(value_9)
                local_t2p_l14393_f59b3f8217_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14394_902c056e86_10 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_12 = local_t2p_l14394_902c056e86_10
                            value_13 = local_t2p_l14392_22b777bd61_2.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = len(value_14.cells)
                            value_16 = int(value_15) & ((1 << 64) - 1)
                            value_17 = float(value_16)
                            value_18 = value_12 < value_17
                            value_19 = value_18
                        finally:
                            _roots.heap.poll()
                        if not value_19:
                            break
                        try:
                            try:
                                value_20 = None
                                try:
                                    value_22 = local_t2p_l14392_22b777bd61_2.get()
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = local_t2p_l14394_902c056e86_10
                                    value_25 = value_24
                                    if math.isnan(value_25):
                                        value_25 = 0
                                    elif math.isinf(value_25):
                                        value_25 = ((1 << 64) - 1) if value_25 > 0 else 0
                                    else:
                                        value_25 = int(value_25)
                                    value_26 = int(value_25) & ((1 << 64) - 1)
                                    if value_26 < 0 or value_26 >= len(value_23.cells):
                                        raise PortableFault(1, None)
                                    value_27 = value_23.cells[value_26].get()
                                    if value_27 is None:
                                        raise PortableFault(1, None)
                                    value_28 = value_27.get()
                                    value_21 = value_28
                                except PortableFault as value_29:
                                    value_20 = value_29
                                    value_21 = None
                                if value_20 is not None:
                                    raise value_20
                                value_21._cell(4).value = True
                            finally:
                                _roots.heap.poll()
                            try:
                                value_30 = None
                                try:
                                    value_32 = local_t2p_l14392_22b777bd61_2.get()
                                    if value_32 is None:
                                        raise PortableFault(1, None)
                                    value_33 = value_32.get()
                                    value_34 = local_t2p_l14394_902c056e86_10
                                    value_35 = value_34
                                    if math.isnan(value_35):
                                        value_35 = 0
                                    elif math.isinf(value_35):
                                        value_35 = ((1 << 64) - 1) if value_35 > 0 else 0
                                    else:
                                        value_35 = int(value_35)
                                    value_36 = int(value_35) & ((1 << 64) - 1)
                                    if value_36 < 0 or value_36 >= len(value_33.cells):
                                        raise PortableFault(1, None)
                                    value_37 = value_33.cells[value_36].get()
                                    if value_37 is None:
                                        raise PortableFault(1, None)
                                    value_38 = value_37.get()
                                    value_31 = value_38
                                except PortableFault as value_39:
                                    value_30 = value_39
                                    value_31 = None
                                value_40 = local_t2p_l14393_f59b3f8217_9.get()
                                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                if value_30 is not None:
                                    raise value_30
                                value_31._cell(5).value = _storage._store_37f69ecb266d05(value_31._cell(5).value, value_41)
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_42 = local_t2p_l14394_902c056e86_10
                                value_43 = value_42 + 1.0
                                local_t2p_l14394_902c056e86_10 = value_43
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_44 = local_t2p_l14391_c16ccb5e90_1.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee(state, value_45)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_import_node_ts_t2p_static_fn_5517_abe39d5754(state, local_t2p_l14395_341874df92_0) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_5517_abe39d5754"
    with state._heap.frame(state, (local_t2p_l14395_341874df92_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14395_341874df92_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_import_node_ts_fulfill_1095____54a0c5eaee(state, value_3)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5438_c34848cbbb = False
def fn_t2p_rt_import_node_ts_t2p_static_fn_5438_c34848cbbb(state, local_t2p_l14396_9aaf8e213b_0, local_t2p_l14397_e71187b662_1) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_5438_c34848cbbb"
    global _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5438_c34848cbbb, unit_fa6768f26563
    if not _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5438_c34848cbbb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5438_c34848cbbb = True
    with state._heap.frame(state, (local_t2p_l14396_9aaf8e213b_0, local_t2p_l14397_e71187b662_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14396_9aaf8e213b_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleEvaluation_1148_8c67692a38(state, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l14398_1bd604ddda_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l14398_1bd604ddda_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l14397_e71187b662_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0):
                    def invoke():
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_5517_abe39d5754(state, capture0)
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        return value_14(value_16)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_5517_abe39d5754, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_5517_abe39d5754), (state, capture0,))
                value_17 = _roots.keep(value_14(value_13))
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l14397_e71187b662_1.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82(state, value_11, value_18, value_20)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5943_089b85f825 = False
def fn_t2p_rt_import_node_ts_t2p_static_fn_5943_089b85f825(state, local_t2p_l14399_76e413b2f7_0, local_t2p_l14400_c5e8ba43da_1) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_5943_089b85f825"
    global _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5943_089b85f825, unit_5f1acd6a945c
    if not _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5943_089b85f825:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_rt_import_node_ts_t2p_static_fn_5943_089b85f825 = True
    with state._heap.frame(state, (local_t2p_l14399_76e413b2f7_0, local_t2p_l14400_c5e8ba43da_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14399_76e413b2f7_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l14400_c5e8ba43da_1.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_8972484688(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = fn_t2p_rt_import_node_ts_returnPromise_1972_53b6daca59(state, value_4, value_10)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_import_node_ts_t2p_static_fn_5884_17390467f5(state, local_t2p_l14401_4f118a98ac_0, local_t2p_l14402_15d2facd47_1) -> None:
    "Generated function: fn_t2p_rt_import_node_ts_t2p_static_fn_5884_17390467f5"
    with state._heap.frame(state, (local_t2p_l14401_4f118a98ac_0, local_t2p_l14402_15d2facd47_1,)) as _roots:
        try:
            try:
                value_3 = local_t2p_l14402_15d2facd47_1.get()
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                value_5 = (value_4._fields[0].get() if value_4._addressed & (1 << 0) else value_4._fields[0])
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = 0.0
                if math.isnan(value_7):
                    value_7 = 0
                elif math.isinf(value_7):
                    value_7 = ((1 << 64) - 1) if value_7 > 0 else 0
                else:
                    value_7 = int(value_7)
                value_8 = int(value_7) & ((1 << 64) - 1)
                if value_8 < 0 or value_8 >= len(value_6.cells):
                    raise PortableFault(1, None)
                value_9 = value_6.cells[value_8].get()
                local_t2p_l14403_5283843297_9 = _roots.bind(_Cell(value_9))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_11 = local_t2p_l14403_5283843297_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_import_node_ts_runJob_5345____fc0c26f599(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l14401_4f118a98ac_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l14403_5283843297_9.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_import_node_ts_t2p_static_fn_5943_089b85f825(state, capture0, capture1)
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_19(value_21, value_23)
                    return _Function(fn_t2p_rt_import_node_ts_t2p_static_fn_5943_089b85f825, invoke, clone, state._function_code(fn_t2p_rt_import_node_ts_t2p_static_fn_5943_089b85f825), (state, capture0, capture1,))
                value_24 = _roots.keep(value_19(value_16, value_18))
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l14401_4f118a98ac_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = fn_t2p_rt_import_node_ts_awaitStep_1807____14b129bf82(state, value_14, value_25, value_27)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_import_node_ts_jobs_1029___initia_bea225dad6(state):
    "Generated function: fn_t2p_rt_import_node_ts_jobs_1029___initia_bea225dad6"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45868_1ae056d025_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45868_1ae056d025_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_import_node_ts_none_1053___initia_266bb869f8 = False
def fn_t2p_rt_import_node_ts_none_1053___initia_266bb869f8(state):
    "Generated function: fn_t2p_rt_import_node_ts_none_1053___initia_266bb869f8"
    global _linked_fn_t2p_rt_import_node_ts_none_1053___initia_266bb869f8, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_import_node_ts_none_1053___initia_266bb869f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_import_node_ts_none_1053___initia_266bb869f8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_import_node_ts_t2p_u7432705f72745_209c61c25d(state):
    "Generated function: fn_t2p_rt_import_node_ts_t2p_u7432705f72745_209c61c25d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_import_node_ts_jobs_1029___initia_bea225dad6(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_import_node_ts_t2p_u7432705f72745_bff2907383(state):
    "Generated function: fn_t2p_rt_import_node_ts_t2p_u7432705f72745_bff2907383"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_import_node_ts_none_1053___initia_266bb869f8(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
