# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_fileapi_ts_FileState_1386____2812117014(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635356636363639366336353631373036393566373437335f7334363639366336353533373436313734363535663331333333383336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9, field10]
        self._addressed = 0

    @property
    def _slot_file_3b9c358f36(self):
        return self._cell(0)

    @property
    def _slot_path_a0af9f865b(self):
        return self._cell(1)

    @property
    def _slot_writing_ee871105e8(self):
        return self._cell(2)

    @property
    def _slot_bytes_277089d91c(self):
        return self._cell(3)

    @property
    def _slot_offset_c1d60fe581(self):
        return self._cell(4)

    @property
    def _slot_size_ccdcbe846f(self):
        return self._cell(5)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(6)

    @property
    def _slot_total_11239872d1(self):
        return self._cell(7)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(8)

    @property
    def _slot_decoder_c9fbd9152b(self):
        return self._cell(9)

    @property
    def _slot_operation_9bf5a24e4a(self):
        return self._cell(10)

_linked_fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0 = False
def fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0(state, local_t2p_l14655_1df63416b4_0):
    "Generated function: fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0"
    global _linked_fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0, unit_eb829ee37b31
    if not _linked_fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0 = True
    with state._heap.frame(state, (local_t2p_l14655_1df63416b4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = _Cell("")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(1.0)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l14655_1df63416b4_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6(capture0):
                    def invoke(argument1, argument2):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_167_5cec608b47(state, capture0, _Cell(argument1), _Cell(argument2))
                    def clone():
                        value_7 = capture0.get()
                        value_8 = value_7.clone() if value_7 is not None else None
                        value_9 = _Cell(value_8)
                        return value_6(value_9)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_167_5cec608b47, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_167_5cec608b47), (state, capture0,))
                value_10 = _roots.keep(value_6(value_5))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsFunctionWithArity_68263_5f7e8be83f(state, value_2, value_3, value_11)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7 = False
def fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, local_t2p_l14656_4dd403075f_0, local_t2p_l14657_7649b2355d_1) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7"
    global _linked_fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7 = True
    with state._heap.frame(state, (local_t2p_l14656_4dd403075f_0, local_t2p_l14657_7649b2355d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14656_4dd403075f_0.get()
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
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l14657_7649b2355d_1.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l14658_84752c982d_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l14658_84752c982d_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_9, value_17)
                _roots.operands[-1].append(value_18)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29 = False
def fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, local_t2p_l14659_23ea1a9d1b_0, local_t2p_l14660_0dd34d95a7_1) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29"
    global _linked_fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29, unit_8bbb157562b1, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29 = True
    with state._heap.frame(state, (local_t2p_l14659_23ea1a9d1b_0, local_t2p_l14660_0dd34d95a7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14659_23ea1a9d1b_0.get()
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
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l14660_0dd34d95a7_1.get()
                        value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l14661_d0e332b02d_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l14661_d0e332b02d_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCall_71831____6e15b14cf3(state, value_7, value_9, value_17)
                _roots.operands[-1].append(value_18)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_forward_1945____fcf90207f3 = False
def fn_t2p_rt_node_fileapi_ts_forward_1945____fcf90207f3(state, local_t2p_l14662_d0a3dea818_0):
    "Generated function: fn_t2p_rt_node_fileapi_ts_forward_1945____fcf90207f3"
    global _linked_fn_t2p_rt_node_fileapi_ts_forward_1945____fcf90207f3, unit_1939b7e81368, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_forward_1945____fcf90207f3:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_forward_1945____fcf90207f3 = True
    with state._heap.frame(state, (local_t2p_l14662_d0a3dea818_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14662_d0a3dea818_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7():
                    def invoke(argument0):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_204_45e7599e28(state, _Cell(argument0))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_204_45e7599e28, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_204_45e7599e28), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_1bcc4940ce(state, value_4, value_6, value_11)
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1 = False
def fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1(state, local_t2p_l14663_90da244316_0, local_t2p_l14664_42dcdd088d_1, local_t2p_l14665_5bfad650e7_2) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1"
    global _linked_fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1, unit_14232b3dff1b
    if not _linked_fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_e as unit_14232b3dff1b
        _linked_fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1 = True
    with state._heap.frame(state, (local_t2p_l14663_90da244316_0, local_t2p_l14664_42dcdd088d_1, local_t2p_l14665_5bfad650e7_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14663_90da244316_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14664_42dcdd088d_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l14665_5bfad650e7_2.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_14232b3dff1b.fn_t2p_rt_promise_ts_jsPromiseAwait_10718___c9c2a8aad5(state, value_6, value_10, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_options_2265____ecf9e56f8b = False
def fn_t2p_rt_node_fileapi_ts_options_2265____ecf9e56f8b(state, local_t2p_l14666_bf4c6f8550_0, local_t2p_l14667_7e3261d523_1) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_options_2265____ecf9e56f8b"
    global _linked_fn_t2p_rt_node_fileapi_ts_options_2265____ecf9e56f8b, unit_73e301235121, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_fileapi_ts_options_2265____ecf9e56f8b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_fileapi_ts_options_2265____ecf9e56f8b = True
    with state._heap.frame(state, (local_t2p_l14666_bf4c6f8550_0, local_t2p_l14667_7e3261d523_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14666_bf4c6f8550_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._read_tag_37f69ecb266d05(value_3, _roots.operands[-1])
                value_5 = value_4 == 0
                value_6 = value_5
                if not value_5:
                    value_7 = local_t2p_l14666_bf4c6f8550_0.get()
                    _roots.operands[-1].append(value_7)
                    value_8 = _storage._read_tag_37f69ecb266d05(value_7, _roots.operands[-1])
                    value_9 = value_8 == 1
                    value_6 = value_9
                value_10 = value_6
                if not value_6:
                    value_11 = local_t2p_l14666_bf4c6f8550_0.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                    _roots.operands[-1].append(value_12)
                    value_13 = _Cell(value_12)
                    _roots.operands[-1].append(value_13)
                    value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_13)
                    value_10 = value_14
                if value_10:
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l14667_7e3261d523_1.get()
                        value_16 = _roots.keep(not (value_15))
                        if value_16:
                            with _roots.heap.statement_context:
                                value_17 = _Cell("t2p: readFile without a text encoding requires the original Buffer value protocol")
                                _roots.operands[-1].append(value_17)
                                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_17)
                                _roots.operands[-1].append(value_18)
                        else:
                            pass
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_19 = local_t2p_l14666_bf4c6f8550_0.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._read_tag_37f69ecb266d05(value_19, _roots.operands[-1])
                value_21 = value_20 == 4
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l14666_bf4c6f8550_0.get()
                        _roots.operands[-1].append(value_22)
                        if value_22.tag != 4:
                            raise PortableFault(1, None)
                        value_23 = value_22._read(0)
                        value_24 = value_23 == "utf8"
                        value_25 = value_24
                        if not value_24:
                            value_26 = local_t2p_l14666_bf4c6f8550_0.get()
                            _roots.operands[-1].append(value_26)
                            if value_26.tag != 4:
                                raise PortableFault(1, None)
                            value_27 = value_26._read(0)
                            value_28 = value_27 == "utf-8"
                            value_25 = value_28
                        value_29 = value_25
                        if not value_25:
                            value_30 = local_t2p_l14666_bf4c6f8550_0.get()
                            _roots.operands[-1].append(value_30)
                            if value_30.tag != 4:
                                raise PortableFault(1, None)
                            value_31 = value_30._read(0)
                            value_32 = value_31 == "UTF8"
                            value_29 = value_32
                        value_33 = value_29
                        if not value_29:
                            value_34 = local_t2p_l14666_bf4c6f8550_0.get()
                            _roots.operands[-1].append(value_34)
                            if value_34.tag != 4:
                                raise PortableFault(1, None)
                            value_35 = value_34._read(0)
                            value_36 = value_35 == "UTF-8"
                            value_33 = value_36
                        if value_33:
                            try:
                                return None
                            finally:
                                _roots.heap.poll()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        value_37 = _Cell("t2p: filesystem text encoding requires its original codec")
                        _roots.operands[-1].append(value_37)
                        value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_37)
                        _roots.operands[-1].append(value_38)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_39 = local_t2p_l14666_bf4c6f8550_0.get()
                _roots.operands[-1].append(value_39)
                value_40 = _storage._read_tag_37f69ecb266d05(value_39, _roots.operands[-1])
                value_41 = value_40 == 6
                if value_41:
                    with _roots.heap.statement_context:
                        value_42 = _Cell("t2p: filesystem options objects require their original live property and abort protocol")
                        _roots.operands[-1].append(value_42)
                        value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_42)
                        _roots.operands[-1].append(value_43)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell("ERR_INVALID_ARG_TYPE")
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l14666_bf4c6f8550_0.get()
                _roots.operands[-1].append(value_47)
                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_49)
                value_51 = "The \"options\" argument must be of type string or an instance of Object. Received " + value_50
                value_52 = value_51 + ""
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_45, value_46, value_53)
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_55)
                _roots.operands[-1].append(value_56)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_aggregate_3031____f0bcbdba4c = False
def fn_t2p_rt_node_fileapi_ts_aggregate_3031____f0bcbdba4c(state, local_t2p_l14668_e3b014f92b_0, local_t2p_l14669_96a24da7db_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_aggregate_3031____f0bcbdba4c"
    global _linked_fn_t2p_rt_node_fileapi_ts_aggregate_3031____f0bcbdba4c, unit_51fda80c043a, unit_894a00b7c76c, unit_8bbb157562b1, unit_c5fed1039dd5, unit_de618a50001c
    if not _linked_fn_t2p_rt_node_fileapi_ts_aggregate_3031____f0bcbdba4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_3 as unit_894a00b7c76c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_rt_node_fileapi_ts_aggregate_3031____f0bcbdba4c = True
    with state._heap.frame(state, (local_t2p_l14668_e3b014f92b_0, local_t2p_l14669_96a24da7db_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14668_e3b014f92b_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l14669_96a24da7db_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _storage._equal_37f69ecb266d05(value_4, value_6)
                if value_7:
                    try:
                        value_8 = local_t2p_l14669_96a24da7db_1.get()
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[0].append(value_9)
                        return value_9
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_10 = unit_894a00b7c76c.fn_t2p_rt_promise_ts_jsAggregateErrorGlobal_fb54b9171a(state)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_12 = local_t2p_l14669_96a24da7db_1.get()
                                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                                value_14 = _Cell(value_13)
                                value_15 = local_t2p_l14668_e3b014f92b_0.get()
                                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                                value_17 = _Cell(value_16)
                                value_18 = _Vector([value_14, value_17], 2)
                                local_t2p_l14670_20fa6506b2_18 = _roots.bind(_Cell(value_18))
                            finally:
                                _roots.heap.poll()
                            value_20 = _roots.keep(local_t2p_l14670_20fa6506b2_18)
                            value_21 = _roots.keep(value_20)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l14669_96a24da7db_1.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell("message")
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_27, value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _roots.keep(_Vector([value_24, value_30], 2))
                        local_t2p_l14671_ece732d261_31 = _roots.bind(_Cell(value_31))
                    value_33 = _roots.keep(local_t2p_l14671_ece732d261_31)
                    value_34 = _roots.keep(value_33)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_11, value_35)
                _roots.operands[-1].append(value_36)
                local_t2p_l14672_d2800b83a9_36 = _roots.bind(_Cell(value_36))
            with _roots.heap.statement_context:
                value_38 = local_t2p_l14672_d2800b83a9_36.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell("code")
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l14669_96a24da7db_1.get()
                _roots.operands[-1].append(value_42)
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell("code")
                _roots.operands[-1].append(value_45)
                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_44, value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_40, value_41, value_47)
            try:
                value_49 = local_t2p_l14672_d2800b83a9_36.get()
                value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                _roots.operands[0].append(value_50)
                return value_50
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_close_3278____f2db0e623c = False
def fn_t2p_rt_node_fileapi_ts_close_3278____f2db0e623c(state, local_t2p_l14673_c14a07896a_0):
    "Generated function: fn_t2p_rt_node_fileapi_ts_close_3278____f2db0e623c"
    global _linked_fn_t2p_rt_node_fileapi_ts_close_3278____f2db0e623c, unit_1939b7e81368, unit_276a81d31fb4, unit_6b7758a62fb4, unit_767dd32693a4, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_node_fileapi_ts_close_3278____f2db0e623c:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_node_fileapi_ts_close_3278____f2db0e623c = True
    with state._heap.frame(state, (local_t2p_l14673_c14a07896a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_6b2e4bc251(state)
            with _roots.heap.statement_context:
                value_3 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l14674_ac7ab45f25_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14673_c14a07896a_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_9660fe3595(state, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l14675_5a0727858e_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l14675_5a0727858e_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l14674_ac7ab45f25_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l14675_5a0727858e_9.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0, capture1):
                    def invoke():
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_345_eb6a993217(state, capture0, capture1)
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        return value_17(value_19, value_21)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_345_eb6a993217, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_345_eb6a993217), (state, capture0, capture1,))
                value_22 = _roots.keep(value_17(value_14, value_16))
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141(state, value_12, value_23)
            with _roots.heap.statement_context:
                value_25 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_25)
                local_t2p_l14676_9986307c88_25 = _roots.bind(_Cell(value_25))
            with _roots.heap.statement_context:
                value_27 = local_t2p_l14674_ac7ab45f25_3.get()
                _roots.operands[-1].append(value_27)
                if value_27 is None:
                    raise PortableFault(1, None)
                value_28 = value_27.get()
                _roots.operands[-1].append(value_28)
                value_29 = (value_28._fields[0].get() if value_28._addressed & (1 << 0) else value_28._fields[0])
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l14676_9986307c88_25.get()
                _roots.operands[-1].append(value_32)
                if value_32 is None:
                    raise PortableFault(1, None)
                value_33 = value_32.get()
                _roots.operands[-1].append(value_33)
                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                _roots.operands[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l14676_9986307c88_25.get()
                _roots.operands[-1].append(value_37)
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                _roots.operands[-1].append(value_38)
                value_39 = (value_38._fields[2].get() if value_38._addressed & (1 << 2) else value_38._fields[2])
                _roots.operands[-1].append(value_39)
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_1bcc4940ce(state, value_31, value_36, value_41)
                _roots.operands[-1].append(value_42)
            with _roots.heap.statement_context:
                value_43 = local_t2p_l14676_9986307c88_25.get()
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
                def value_48():
                    def invoke(argument0):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_401_b8d1d9f9c6(state, _Cell(argument0))
                    def clone():
                        return value_48()
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_401_b8d1d9f9c6, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_401_b8d1d9f9c6), (state, ))
                value_49 = _roots.keep(value_48())
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0(state, value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseFinallyIntrin_8a8a0c84de(state, value_47, value_52)
                _roots.operands[-1].append(value_53)
                local_t2p_l14677_f458e4f277_53 = _roots.bind(_Cell(value_53))
            with _roots.heap.statement_context:
                value_55 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_55)
                local_t2p_l14678_9f640d0d73_55 = _roots.bind(_Cell(value_55))
            with _roots.heap.statement_context:
                value_57 = local_t2p_l14677_f458e4f277_53.get()
                _roots.operands[-1].append(value_57)
                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                _roots.operands[-1].append(value_58)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l14678_9f640d0d73_55.get()
                _roots.operands[-1].append(value_60)
                if value_60 is None:
                    raise PortableFault(1, None)
                value_61 = value_60.get()
                _roots.operands[-1].append(value_61)
                value_62 = (value_61._fields[1].get() if value_61._addressed & (1 << 1) else value_61._fields[1])
                _roots.operands[-1].append(value_62)
                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                _roots.operands[-1].append(value_63)
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l14678_9f640d0d73_55.get()
                _roots.operands[-1].append(value_65)
                if value_65 is None:
                    raise PortableFault(1, None)
                value_66 = value_65.get()
                _roots.operands[-1].append(value_66)
                value_67 = (value_66._fields[2].get() if value_66._addressed & (1 << 2) else value_66._fields[2])
                _roots.operands[-1].append(value_67)
                value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                value_70 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_1bcc4940ce(state, value_59, value_64, value_69)
                _roots.operands[-1].append(value_70)
            try:
                value_71 = local_t2p_l14678_9f640d0d73_55.get()
                if value_71 is None:
                    raise PortableFault(1, None)
                value_72 = value_71.get()
                value_73 = (value_72._fields[0].get() if value_72._addressed & (1 << 0) else value_72._fields[0])
                value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                _roots.operands[0].append(value_74)
                return value_74
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_withClose_4175____3207cf7fe8 = False
def fn_t2p_rt_node_fileapi_ts_withClose_4175____3207cf7fe8(state, local_t2p_l14679_c54f1dea5d_0):
    "Generated function: fn_t2p_rt_node_fileapi_ts_withClose_4175____3207cf7fe8"
    global _linked_fn_t2p_rt_node_fileapi_ts_withClose_4175____3207cf7fe8, unit_1939b7e81368, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_node_fileapi_ts_withClose_4175____3207cf7fe8:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_node_fileapi_ts_withClose_4175____3207cf7fe8 = True
    with state._heap.frame(state, (local_t2p_l14679_c54f1dea5d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l14680_963bd5edb6_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14679_c54f1dea5d_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[10].get() if value_5._addressed & (1 << 10) else value_5._fields[10])
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[0].get() if value_7._addressed & (1 << 0) else value_7._fields[0])
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l14679_c54f1dea5d_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_431_8b737c869c(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_431_8b737c869c, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_431_8b737c869c), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0(state, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l14679_c54f1dea5d_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                def value_22(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_444_c9da1444e9(state, capture0, _Cell(argument1))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _Cell(value_23)
                        return value_22(value_24)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_444_c9da1444e9, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_444_c9da1444e9), (state, capture0,))
                value_25 = _roots.keep(value_22(value_21))
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0(state, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_1bcc4940ce(state, value_10, value_19, value_28)
                _roots.operands[-1].append(value_29)
                local_t2p_l14681_23ee47d1fc_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = local_t2p_l14680_963bd5edb6_2.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l14681_23ee47d1fc_29.get()
                _roots.operands[-1].append(value_33)
                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, value_32, value_35)
            try:
                value_37 = local_t2p_l14680_963bd5edb6_2.get()
                if value_37 is None:
                    raise PortableFault(1, None)
                value_38 = value_37.get()
                value_39 = (value_38._fields[0].get() if value_38._addressed & (1 << 0) else value_38._fields[0])
                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_readChunk_4726____cd873aaeef = False
def fn_t2p_rt_node_fileapi_ts_readChunk_4726____cd873aaeef(state, local_t2p_l14682_5ad4b0e3e0_0) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_readChunk_4726____cd873aaeef"
    global _linked_fn_t2p_rt_node_fileapi_ts_readChunk_4726____cd873aaeef, unit_276a81d31fb4, unit_6b7758a62fb4, unit_767dd32693a4, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_node_fileapi_ts_readChunk_4726____cd873aaeef:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_node_fileapi_ts_readChunk_4726____cd873aaeef = True
    with state._heap.frame(state, (local_t2p_l14682_5ad4b0e3e0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_6b2e4bc251(state)
            with _roots.heap.statement_context:
                value_3 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l14683_85a8ee7f9d_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14682_5ad4b0e3e0_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l14682_5ad4b0e3e0_0.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                _roots.operands[-1].append(value_10)
                value_11 = (value_10._fields[6].get() if value_10._addressed & (1 << 6) else value_10._fields[6])
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_3050cd052f(state, value_8, value_12)
                _roots.operands[-1].append(value_13)
                local_t2p_l14684_ac123bb202_13 = _roots.bind(_Cell(value_13))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l14685_669d01446d_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l14685_669d01446d_15)
                    value_18 = _roots.keep(value_17)
                local_t2p_l14686_8d4e1a404d_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = local_t2p_l14684_ac123bb202_13.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l14683_85a8ee7f9d_3.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l14684_ac123bb202_13.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _roots.keep(local_t2p_l14686_8d4e1a404d_18)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                def value_28(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_494_2d052fd1cf(state, capture0, capture1, capture2)
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture2.get()
                        value_34 = _Cell(value_33)
                        return value_28(value_30, value_32, value_34)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_494_2d052fd1cf, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_494_2d052fd1cf), (state, capture0, capture1, capture2,))
                value_35 = _roots.keep(value_28(value_23, value_25, value_27))
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141(state, value_21, value_36)
            with _roots.heap.statement_context:
                value_38 = local_t2p_l14683_85a8ee7f9d_3.get()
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
                value_43 = fn_t2p_rt_node_fileapi_ts_forward_1945____fcf90207f3(state, value_42)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l14682_5ad4b0e3e0_0.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _roots.keep(local_t2p_l14686_8d4e1a404d_18)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                def value_49(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_524_621ea3c60d(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture1.get()
                        value_53 = _Cell(value_52)
                        return value_49(value_51, value_53)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_524_621ea3c60d, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_524_621ea3c60d), (state, capture0, capture1,))
                value_54 = _roots.keep(value_49(value_46, value_48))
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l14682_5ad4b0e3e0_0.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                def value_58(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_556_aa0a43a956(state, capture0, _Cell(argument1))
                    def clone():
                        value_59 = capture0.get()
                        value_60 = _Cell(value_59)
                        return value_58(value_60)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_556_aa0a43a956, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_556_aa0a43a956), (state, capture0,))
                value_61 = _roots.keep(value_58(value_57))
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1(state, value_44, value_55, value_62)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_readBody_5654____304ae4725f = False
def fn_t2p_rt_node_fileapi_ts_readBody_5654____304ae4725f(state, local_t2p_l14687_e13570c581_0) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_readBody_5654____304ae4725f"
    global _linked_fn_t2p_rt_node_fileapi_ts_readBody_5654____304ae4725f, unit_6b7758a62fb4, unit_767dd32693a4, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_node_fileapi_ts_readBody_5654____304ae4725f:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_node_fileapi_ts_readBody_5654____304ae4725f = True
    with state._heap.frame(state, (local_t2p_l14687_e13570c581_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_2)
                local_t2p_l14688_01f835ed1a_2 = _roots.bind(_Cell(value_2))
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14687_e13570c581_0.get()
                _roots.operands[-1].append(value_4)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                _roots.operands[-1].append(value_5)
                value_6 = (value_5._fields[0].get() if value_5._addressed & (1 << 0) else value_5._fields[0])
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_742f1eb796(state, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l14689_c162ee1779_8 = _roots.bind(_Cell(value_8))
            try:
                local_t2p_l14690_53d8573ea7_9 = _roots.bind(_Cell(0.0))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_11 = local_t2p_l14689_c162ee1779_8.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l14688_01f835ed1a_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l14689_c162ee1779_8.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _roots.keep(local_t2p_l14690_53d8573ea7_9)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_581_05eb79f529(state, capture0, capture1, capture2)
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_19(value_21, value_23, value_25)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_581_05eb79f529, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_581_05eb79f529), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_19(value_14, value_16, value_18))
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141(state, value_12, value_27)
            with _roots.heap.statement_context:
                value_29 = local_t2p_l14688_01f835ed1a_2.get()
                _roots.operands[-1].append(value_29)
                if value_29 is None:
                    raise PortableFault(1, None)
                value_30 = value_29.get()
                _roots.operands[-1].append(value_30)
                value_31 = (value_30._fields[0].get() if value_30._addressed & (1 << 0) else value_30._fields[0])
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = fn_t2p_rt_node_fileapi_ts_forward_1945____fcf90207f3(state, value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l14687_e13570c581_0.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _roots.keep(local_t2p_l14690_53d8573ea7_9)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                def value_40(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_614_5063120aa9(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        return value_40(value_42, value_44)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_614_5063120aa9, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_614_5063120aa9), (state, capture0, capture1,))
                value_45 = _roots.keep(value_40(value_37, value_39))
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l14687_e13570c581_0.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                def value_49(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_645_4903df10f6(state, capture0, _Cell(argument1))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _Cell(value_50)
                        return value_49(value_51)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_645_4903df10f6, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_645_4903df10f6), (state, capture0,))
                value_52 = _roots.keep(value_49(value_48))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1(state, value_35, value_46, value_53)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_writeChunk_6542___611e3ba62a = False
def fn_t2p_rt_node_fileapi_ts_writeChunk_6542___611e3ba62a(state, local_t2p_l14691_bad7168edb_0) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_writeChunk_6542___611e3ba62a"
    global _linked_fn_t2p_rt_node_fileapi_ts_writeChunk_6542___611e3ba62a, unit_276a81d31fb4, unit_6b7758a62fb4, unit_767dd32693a4, unit_8bbb157562b1, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_node_fileapi_ts_writeChunk_6542___611e3ba62a:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_node_fileapi_ts_writeChunk_6542___611e3ba62a = True
    with state._heap.frame(state, (local_t2p_l14691_bad7168edb_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_6b2e4bc251(state)
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14691_bad7168edb_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[4].get() if value_4._addressed & (1 << 4) else value_4._fields[4])
                value_6 = local_t2p_l14691_bad7168edb_0.get()
                _roots.operands[-1].append(value_6)
                if value_6 is None:
                    raise PortableFault(1, None)
                value_7 = value_6.get()
                _roots.operands[-1].append(value_7)
                value_8 = (value_7._fields[3].get() if value_7._addressed & (1 << 3) else value_7._fields[3])
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = _roots.keep(len(value_9.cells))
                value_11 = int(value_10) & ((1 << 64) - 1)
                value_12 = float(value_11)
                value_13 = value_5 == value_12
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = local_t2p_l14691_bad7168edb_0.get()
                        _roots.operands[-1].append(value_14)
                        if value_14 is None:
                            raise PortableFault(1, None)
                        value_15 = value_14.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = (value_15._fields[10].get() if value_15._addressed & (1 << 10) else value_15._fields[10])
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, value_17, value_19)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_21 = local_t2p_l14691_bad7168edb_0.get()
                _roots.operands[-1].append(value_21)
                if value_21 is None:
                    raise PortableFault(1, None)
                value_22 = value_21.get()
                _roots.operands[-1].append(value_22)
                value_23 = (value_22._fields[3].get() if value_22._addressed & (1 << 3) else value_22._fields[3])
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                _roots.operands[-1].append(value_24)
                value_25 = _roots.keep(len(value_24.cells))
                value_26 = int(value_25) & ((1 << 64) - 1)
                value_27 = float(value_26)
                value_28 = local_t2p_l14691_bad7168edb_0.get()
                _roots.operands[-1].append(value_28)
                if value_28 is None:
                    raise PortableFault(1, None)
                value_29 = value_28.get()
                _roots.operands[-1].append(value_29)
                value_30 = (value_29._fields[4].get() if value_29._addressed & (1 << 4) else value_29._fields[4])
                value_31 = value_27 - value_30
                value_32 = value_31 < 524288.0
                if value_32:
                    value_34 = local_t2p_l14691_bad7168edb_0.get()
                    _roots.operands[-1].append(value_34)
                    if value_34 is None:
                        raise PortableFault(1, None)
                    value_35 = value_34.get()
                    _roots.operands[-1].append(value_35)
                    value_36 = (value_35._fields[3].get() if value_35._addressed & (1 << 3) else value_35._fields[3])
                    _roots.operands[-1].append(value_36)
                    if value_36 is None:
                        raise PortableFault(1, None)
                    value_37 = value_36.get()
                    _roots.operands[-1].append(value_37)
                    value_38 = _roots.keep(len(value_37.cells))
                    value_39 = int(value_38) & ((1 << 64) - 1)
                    value_40 = float(value_39)
                    value_41 = local_t2p_l14691_bad7168edb_0.get()
                    _roots.operands[-1].append(value_41)
                    if value_41 is None:
                        raise PortableFault(1, None)
                    value_42 = value_41.get()
                    _roots.operands[-1].append(value_42)
                    value_43 = (value_42._fields[4].get() if value_42._addressed & (1 << 4) else value_42._fields[4])
                    value_44 = value_40 - value_43
                    value_33 = value_44
                else:
                    value_33 = 524288.0
                local_t2p_l14692_0d3fee87b7_44 = value_33
            with _roots.heap.statement_context:
                value_46 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_46)
                local_t2p_l14693_0e68273656_46 = _roots.bind(_Cell(value_46))
            with _roots.heap.statement_context:
                value_48 = local_t2p_l14691_bad7168edb_0.get()
                _roots.operands[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _roots.operands[-1].append(value_49)
                value_50 = (value_49._fields[0].get() if value_49._addressed & (1 << 0) else value_49._fields[0])
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l14691_bad7168edb_0.get()
                _roots.operands[-1].append(value_52)
                if value_52 is None:
                    raise PortableFault(1, None)
                value_53 = value_52.get()
                _roots.operands[-1].append(value_53)
                value_54 = (value_53._fields[3].get() if value_53._addressed & (1 << 3) else value_53._fields[3])
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l14691_bad7168edb_0.get()
                _roots.operands[-1].append(value_56)
                if value_56 is None:
                    raise PortableFault(1, None)
                value_57 = value_56.get()
                _roots.operands[-1].append(value_57)
                value_58 = (value_57._fields[4].get() if value_57._addressed & (1 << 4) else value_57._fields[4])
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = local_t2p_l14692_0d3fee87b7_44
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                value_62 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_df06c17fe7(state, value_51, value_55, value_59, value_61)
                _roots.operands[-1].append(value_62)
                local_t2p_l14694_0c335258a1_62 = _roots.bind(_Cell(value_62))
            try:
                local_t2p_l14695_1c649ff19a_63 = _roots.bind(_Cell(0.0))
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_65 = local_t2p_l14694_0c335258a1_62.get()
                _roots.operands[-1].append(value_65)
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = local_t2p_l14693_0e68273656_46.get()
                _roots.operands[-1].append(value_67)
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = local_t2p_l14694_0c335258a1_62.get()
                _roots.operands[-1].append(value_69)
                value_70 = _Cell(value_69)
                _roots.operands[-1].append(value_70)
                value_71 = _roots.keep(local_t2p_l14695_1c649ff19a_63)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                def value_73(capture0, capture1, capture2):
                    def invoke():
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_695_54565856c8(state, capture0, capture1, capture2)
                    def clone():
                        value_74 = capture0.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture1.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture2.get()
                        value_79 = _Cell(value_78)
                        return value_73(value_75, value_77, value_79)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_695_54565856c8, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_695_54565856c8), (state, capture0, capture1, capture2,))
                value_80 = _roots.keep(value_73(value_68, value_70, value_72))
                value_81 = _Cell(value_80)
                _roots.operands[-1].append(value_81)
                value_82 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141(state, value_66, value_81)
            with _roots.heap.statement_context:
                value_83 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_83)
                local_t2p_l14696_11ebbcbcec_83 = _roots.bind(_Cell(value_83))
            with _roots.heap.statement_context:
                value_85 = local_t2p_l14693_0e68273656_46.get()
                _roots.operands[-1].append(value_85)
                if value_85 is None:
                    raise PortableFault(1, None)
                value_86 = value_85.get()
                _roots.operands[-1].append(value_86)
                value_87 = (value_86._fields[0].get() if value_86._addressed & (1 << 0) else value_86._fields[0])
                _roots.operands[-1].append(value_87)
                value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                _roots.operands[-1].append(value_88)
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                value_90 = fn_t2p_rt_node_fileapi_ts_forward_1945____fcf90207f3(state, value_89)
                _roots.operands[-1].append(value_90)
                value_91 = _Cell(value_90)
                _roots.operands[-1].append(value_91)
                value_92 = local_t2p_l14696_11ebbcbcec_83.get()
                _roots.operands[-1].append(value_92)
                value_93 = _Cell(value_92)
                _roots.operands[-1].append(value_93)
                def value_94(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_736_6e311c7fea(state, capture0, _Cell(argument1))
                    def clone():
                        value_95 = capture0.get()
                        value_96 = _Cell(value_95)
                        return value_94(value_96)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_736_6e311c7fea, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_736_6e311c7fea), (state, capture0,))
                value_97 = _roots.keep(value_94(value_93))
                value_98 = _Cell(value_97)
                _roots.operands[-1].append(value_98)
                value_99 = local_t2p_l14696_11ebbcbcec_83.get()
                _roots.operands[-1].append(value_99)
                value_100 = _Cell(value_99)
                _roots.operands[-1].append(value_100)
                def value_101(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_744_f36a9b9e1e(state, capture0, _Cell(argument1))
                    def clone():
                        value_102 = capture0.get()
                        value_103 = _Cell(value_102)
                        return value_101(value_103)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_744_f36a9b9e1e, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_744_f36a9b9e1e), (state, capture0,))
                value_104 = _roots.keep(value_101(value_100))
                value_105 = _Cell(value_104)
                _roots.operands[-1].append(value_105)
                value_106 = fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1(state, value_91, value_98, value_105)
            with _roots.heap.statement_context:
                value_107 = local_t2p_l14696_11ebbcbcec_83.get()
                _roots.operands[-1].append(value_107)
                if value_107 is None:
                    raise PortableFault(1, None)
                value_108 = value_107.get()
                _roots.operands[-1].append(value_108)
                value_109 = (value_108._fields[0].get() if value_108._addressed & (1 << 0) else value_108._fields[0])
                _roots.operands[-1].append(value_109)
                value_110 = _storage._copy_37f69ecb266d05(value_109, False)
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = local_t2p_l14691_bad7168edb_0.get()
                _roots.operands[-1].append(value_112)
                value_113 = _Cell(value_112)
                _roots.operands[-1].append(value_113)
                value_114 = local_t2p_l14692_0d3fee87b7_44
                value_115 = _Cell(value_114)
                _roots.operands[-1].append(value_115)
                value_116 = _roots.keep(local_t2p_l14695_1c649ff19a_63)
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                def value_118(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_754_c4dfeb55b7(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_119 = capture0.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture1.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture2.get()
                        value_124 = _Cell(value_123)
                        return value_118(value_120, value_122, value_124)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_754_c4dfeb55b7, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_754_c4dfeb55b7), (state, capture0, capture1, capture2,))
                value_125 = _roots.keep(value_118(value_113, value_115, value_117))
                value_126 = _Cell(value_125)
                _roots.operands[-1].append(value_126)
                value_127 = local_t2p_l14691_bad7168edb_0.get()
                _roots.operands[-1].append(value_127)
                value_128 = _Cell(value_127)
                _roots.operands[-1].append(value_128)
                def value_129(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_772_9203985208(state, capture0, _Cell(argument1))
                    def clone():
                        value_130 = capture0.get()
                        value_131 = _Cell(value_130)
                        return value_129(value_131)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_772_9203985208, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_772_9203985208), (state, capture0,))
                value_132 = _roots.keep(value_129(value_128))
                value_133 = _Cell(value_132)
                _roots.operands[-1].append(value_133)
                value_134 = fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1(state, value_111, value_126, value_133)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_openState_7972____349dc66ff7 = False
def fn_t2p_rt_node_fileapi_ts_openState_7972____349dc66ff7(state, local_t2p_l14697_676c300248_0, local_t2p_l14698_c266361c0b_1, local_t2p_l14699_dae10fdcd1_2, local_t2p_l14700_7e2ea6430c_3):
    "Generated function: fn_t2p_rt_node_fileapi_ts_openState_7972____349dc66ff7"
    global _linked_fn_t2p_rt_node_fileapi_ts_openState_7972____349dc66ff7, unit_17d8b380b5d6, unit_6b7758a62fb4, unit_74a4c8d757c9, unit_767dd32693a4, unit_d6b98c02d7a7
    if not _linked_fn_t2p_rt_node_fileapi_ts_openState_7972____349dc66ff7:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
        from pcc_node_runtime.runtime.units.runtime_source import node_fs_options_2f725d0ffd as unit_74a4c8d757c9
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        _linked_fn_t2p_rt_node_fileapi_ts_openState_7972____349dc66ff7 = True
    with state._heap.frame(state, (local_t2p_l14697_676c300248_0, local_t2p_l14698_c266361c0b_1, local_t2p_l14699_dae10fdcd1_2, local_t2p_l14700_7e2ea6430c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_5)
                local_t2p_l14701_d27869da2e_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_9 = _roots.keep(None)
                                try:
                                    value_11 = local_t2p_l14697_676c300248_0.get()
                                    _roots.operands[-1].append(value_11)
                                    if value_11 is None:
                                        raise PortableFault(1, None)
                                    value_12 = value_11.get()
                                    _roots.operands[-1].append(value_12)
                                    value_10 = value_12
                                except PortableFault as value_13:
                                    value_9 = value_13
                                    value_10 = None
                                value_14 = local_t2p_l14698_c266361c0b_1.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                value_17 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_2a2603d5fb(state, value_16)
                                if value_9 is not None:
                                    raise value_9
                                value_10._cell(1).value = value_17
                            with _roots.heap.statement_context:
                                value_18 = local_t2p_l14699_dae10fdcd1_2.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_nodeFilesystem_bd34220764(state, value_20)
                                local_t2p_l14702_1fd73502d6_21 = value_21
                            with _roots.heap.statement_context:
                                value_23 = local_t2p_l14700_7e2ea6430c_3.get()
                                _roots.operands[-1].append(value_23)
                                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                                _roots.operands[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(438.0)
                                _roots.operands[-1].append(value_26)
                                value_27 = unit_74a4c8d757c9.fn_t2p_rt_node_fs_options_ts_nodeFilesystem_84f0f1c358(state, value_25, value_26)
                                local_t2p_l14703_62651c9c8c_27 = value_27
                            with _roots.heap.statement_context:
                                value_29 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_c5578d8ff3(state)
                            with _roots.heap.statement_context:
                                value_30 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                                _roots.operands[-1].append(value_30)
                                local_t2p_l14704_9b031c30b3_30 = _roots.bind(_Cell(value_30))
                            with _roots.heap.statement_context:
                                value_32 = local_t2p_l14697_676c300248_0.get()
                                _roots.operands[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _roots.operands[-1].append(value_33)
                                value_34 = (value_33._fields[1].get() if value_33._addressed & (1 << 1) else value_33._fields[1])
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = local_t2p_l14702_1fd73502d6_21
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = local_t2p_l14703_62651c9c8c_27
                                value_39 = _Cell(value_38)
                                _roots.operands[-1].append(value_39)
                                value_40 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_f50d4b3d08(state, value_35, value_37, value_39)
                                _roots.operands[-1].append(value_40)
                                local_t2p_l14705_ae8623a4cc_40 = _roots.bind(_Cell(value_40))
                            with _roots.heap.statement_context:
                                value_42 = local_t2p_l14705_ae8623a4cc_40.get()
                                _roots.operands[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _roots.operands[-1].append(value_43)
                                value_44 = local_t2p_l14697_676c300248_0.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _roots.operands[-1].append(value_45)
                                value_46 = local_t2p_l14704_9b031c30b3_30.get()
                                _roots.operands[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _roots.operands[-1].append(value_47)
                                value_48 = local_t2p_l14705_ae8623a4cc_40.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _roots.operands[-1].append(value_49)
                                def value_50(capture0, capture1, capture2):
                                    def invoke():
                                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_836_eefc492ce2(state, capture0, capture1, capture2)
                                    def clone():
                                        value_51 = capture0.get()
                                        value_52 = _Cell(value_51)
                                        value_53 = capture1.get()
                                        value_54 = _Cell(value_53)
                                        value_55 = capture2.get()
                                        value_56 = _Cell(value_55)
                                        return value_50(value_52, value_54, value_56)
                                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_836_eefc492ce2, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_836_eefc492ce2), (state, capture0, capture1, capture2,))
                                value_57 = _roots.keep(value_50(value_45, value_47, value_49))
                                value_58 = _Cell(value_57)
                                _roots.operands[-1].append(value_58)
                                value_59 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_jsNodeFi_6d26322141(state, value_43, value_58)
                            with _roots.heap.statement_context:
                                value_60 = local_t2p_l14704_9b031c30b3_30.get()
                                _roots.operands[-1].append(value_60)
                                if value_60 is None:
                                    raise PortableFault(1, None)
                                value_61 = value_60.get()
                                _roots.operands[-1].append(value_61)
                                value_62 = (value_61._fields[0].get() if value_61._addressed & (1 << 0) else value_61._fields[0])
                                _roots.operands[-1].append(value_62)
                                value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                                _roots.operands[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _roots.operands[-1].append(value_64)
                                value_65 = fn_t2p_rt_node_fileapi_ts_forward_1945____fcf90207f3(state, value_64)
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _roots.operands[-1].append(value_66)
                                value_67 = local_t2p_l14701_d27869da2e_5.get()
                                _roots.operands[-1].append(value_67)
                                value_68 = _Cell(value_67)
                                _roots.operands[-1].append(value_68)
                                def value_69(capture0):
                                    def invoke(argument1):
                                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_870_05b5363754(state, capture0, _Cell(argument1))
                                    def clone():
                                        value_70 = capture0.get()
                                        value_71 = _Cell(value_70)
                                        return value_69(value_71)
                                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_870_05b5363754, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_870_05b5363754), (state, capture0,))
                                value_72 = _roots.keep(value_69(value_68))
                                value_73 = _Cell(value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = local_t2p_l14701_d27869da2e_5.get()
                                _roots.operands[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _roots.operands[-1].append(value_75)
                                def value_76(capture0):
                                    def invoke(argument1):
                                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_878_0764ecd2ad(state, capture0, _Cell(argument1))
                                    def clone():
                                        value_77 = capture0.get()
                                        value_78 = _Cell(value_77)
                                        return value_76(value_78)
                                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_878_0764ecd2ad, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_878_0764ecd2ad), (state, capture0,))
                                value_79 = _roots.keep(value_76(value_75))
                                value_80 = _Cell(value_79)
                                _roots.operands[-1].append(value_80)
                                value_81 = fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1(state, value_66, value_73, value_80)
                    except _Thrown as value_8:
                        if value_8.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l14706_97ccc8bfd2_81 = _roots.bind(_Cell(value_8.value))
                                with _roots.heap.statement_context:
                                    value_83 = local_t2p_l14701_d27869da2e_5.get()
                                    _roots.operands[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _roots.operands[-1].append(value_84)
                                    value_85 = local_t2p_l14706_97ccc8bfd2_81.get()
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_84, value_87)
                        else:
                            raise
                except BaseException as value_8:
                    value_7 = value_8
                if not isinstance(value_7, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_7):
                            pass
                    except BaseException as value_8:
                        value_7 = value_8
                if value_7 is not None:
                    raise value_7
            with _roots.heap.statement_context:
                value_89 = local_t2p_l14701_d27869da2e_5.get()
                _roots.operands[-1].append(value_89)
                if value_89 is None:
                    raise PortableFault(1, None)
                value_90 = value_89.get()
                _roots.operands[-1].append(value_90)
                value_91 = (value_90._fields[0].get() if value_90._addressed & (1 << 0) else value_90._fields[0])
                _roots.operands[-1].append(value_91)
                value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                _roots.operands[-1].append(value_92)
                raise _Return(value_92)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_jsNodeFileApiCall_29f7719555 = False
def fn_t2p_rt_node_fileapi_ts_jsNodeFileApiCall_29f7719555(state, local_t2p_l14707_810dab56bd_0, local_t2p_l14708_718685fe9b_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_jsNodeFileApiCall_29f7719555"
    global _linked_fn_t2p_rt_node_fileapi_ts_jsNodeFileApiCall_29f7719555, unit_232313f05355, unit_276a81d31fb4, unit_73e301235121, unit_767dd32693a4, unit_8216e04c66d9, unit_898a9f7f16b7, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b469c5e5fcf3, unit_d6b98c02d7a7, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_t2p_rt_node_fileapi_ts_jsNodeFileApiCall_29f7719555:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_node_runtime.runtime.units.runtime_source import node_write_options_6dc6e0aa5d as unit_898a9f7f16b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_8 as unit_d6b98c02d7a7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_rt_node_fileapi_ts_jsNodeFileApiCall_29f7719555 = True
    with state._heap.frame(state, (local_t2p_l14707_810dab56bd_0, local_t2p_l14708_718685fe9b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                _roots.operands[-1].append(value_3)
                local_t2p_l14709_dc1ed8ee0b_3 = _roots.bind(_Cell(value_3))
            with _roots.heap.statement_context:
                value_5 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_7 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_6b2e4bc251(state)
                            with _roots.heap.statement_context:
                                value_8 = local_t2p_l14708_718685fe9b_1.get()
                                _roots.operands[-1].append(value_8)
                                value_9 = _Cell(value_8)
                                _roots.operands[-1].append(value_9)
                                value_10 = local_t2p_l14707_810dab56bd_0.get()
                                if value_10:
                                    value_11 = 2.0
                                else:
                                    value_11 = 1.0
                                value_12 = _Cell(value_11)
                                _roots.operands[-1].append(value_12)
                                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_9, value_12)
                                _roots.operands[-1].append(value_13)
                                local_t2p_l14710_b780872918_13 = _roots.bind(_Cell(value_13))
                            with _roots.heap.statement_context:
                                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                                _roots.operands[-1].append(value_15)
                                local_t2p_l14711_6e88de808b_15 = _roots.bind(_Cell(value_15))
                            with _roots.heap.statement_context:
                                value_17 = _Cell("r")
                                _roots.operands[-1].append(value_17)
                                value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_17)
                                _roots.operands[-1].append(value_18)
                                local_t2p_l14712_e435178f96_18 = _roots.bind(_Cell(value_18))
                            with _roots.heap.statement_context:
                                value_20 = _Cell(438.0)
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsNumber_13236____9f34a71c16(state, value_20)
                                _roots.operands[-1].append(value_21)
                                local_t2p_l14713_9dd4af0fa5_21 = _roots.bind(_Cell(value_21))
                            with _roots.heap.statement_context:
                                value_23 = local_t2p_l14707_810dab56bd_0.get()
                                if value_23:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_24 = local_t2p_l14710_b780872918_13.get()
                                            _roots.operands[-1].append(value_24)
                                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                            _roots.operands[-1].append(value_25)
                                            value_26 = _Cell(value_25)
                                            _roots.operands[-1].append(value_26)
                                            value_27 = unit_898a9f7f16b7.fn_t2p_rt_node_write_options_ts_nodeWriteOp_cdaaa1642f(state, value_26)
                                            _roots.operands[-1].append(value_27)
                                            local_t2p_l14711_6e88de808b_15.value = _storage._store_37f69ecb266d05(local_t2p_l14711_6e88de808b_15.value, value_27)
                                        with _roots.heap.statement_context:
                                            value_28 = local_t2p_l14711_6e88de808b_15.get()
                                            _roots.operands[-1].append(value_28)
                                            value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                                            _roots.operands[-1].append(value_29)
                                            value_30 = _Cell(value_29)
                                            _roots.operands[-1].append(value_30)
                                            value_31 = _Cell("flag")
                                            _roots.operands[-1].append(value_31)
                                            value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_30, value_31)
                                            _roots.operands[-1].append(value_32)
                                            local_t2p_l14714_177def105e_32 = _roots.bind(_Cell(value_32))
                                        with _roots.heap.statement_context:
                                            value_34 = local_t2p_l14714_177def105e_32.get()
                                            _roots.operands[-1].append(value_34)
                                            value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                            _roots.operands[-1].append(value_35)
                                            value_36 = _Cell(value_35)
                                            _roots.operands[-1].append(value_36)
                                            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_36)
                                            if value_37:
                                                value_39 = local_t2p_l14714_177def105e_32.get()
                                                _roots.operands[-1].append(value_39)
                                                value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                                                _roots.operands[-1].append(value_40)
                                                value_38 = value_40
                                            else:
                                                value_41 = _Cell("w")
                                                _roots.operands[-1].append(value_41)
                                                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_41)
                                                _roots.operands[-1].append(value_42)
                                                value_38 = value_42
                                            local_t2p_l14712_e435178f96_18.value = _storage._store_37f69ecb266d05(local_t2p_l14712_e435178f96_18.value, value_38)
                                        with _roots.heap.statement_context:
                                            value_43 = local_t2p_l14711_6e88de808b_15.get()
                                            _roots.operands[-1].append(value_43)
                                            value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                                            _roots.operands[-1].append(value_44)
                                            value_45 = _Cell(value_44)
                                            _roots.operands[-1].append(value_45)
                                            value_46 = _Cell("flush")
                                            _roots.operands[-1].append(value_46)
                                            value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_45, value_46)
                                            _roots.operands[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _roots.operands[-1].append(value_48)
                                            value_49 = unit_898a9f7f16b7.fn_t2p_rt_node_write_options_ts_nodeWriteFl_8f749105ca(state, value_48)
                                else:
                                    with _roots.heap.statement_context:
                                        value_50 = local_t2p_l14710_b780872918_13.get()
                                        _roots.operands[-1].append(value_50)
                                        value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                                        _roots.operands[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _roots.operands[-1].append(value_52)
                                        value_53 = _Cell(False)
                                        _roots.operands[-1].append(value_53)
                                        value_54 = fn_t2p_rt_node_fileapi_ts_options_2265____ecf9e56f8b(state, value_52, value_53)
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_55 = _Vector([], 0)
                                        local_t2p_l14715_dd9bed9bf0_55 = _roots.bind(_Cell(value_55))
                                    finally:
                                        _roots.heap.poll()
                                    value_57 = _roots.keep(local_t2p_l14715_dd9bed9bf0_55)
                                    value_58 = _roots.keep(value_57)
                                local_t2p_l14716_63d615b1a8_58 = _roots.bind(_Cell(value_58))
                            with _roots.heap.statement_context:
                                value_60 = local_t2p_l14707_810dab56bd_0.get()
                                if value_60:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_61 = local_t2p_l14708_718685fe9b_1.get()
                                            _roots.operands[-1].append(value_61)
                                            value_62 = _Cell(value_61)
                                            _roots.operands[-1].append(value_62)
                                            value_63 = _Cell(1.0)
                                            _roots.operands[-1].append(value_63)
                                            value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_62, value_63)
                                            _roots.operands[-1].append(value_64)
                                            local_t2p_l14717_b7bcb63983_64 = _roots.bind(_Cell(value_64))
                                        with _roots.heap.statement_context:
                                            value_66 = local_t2p_l14717_b7bcb63983_64.get()
                                            _roots.operands[-1].append(value_66)
                                            value_67 = _storage._read_tag_37f69ecb266d05(value_66, _roots.operands[-1])
                                            value_68 = value_67 != 4
                                            if value_68:
                                                def value_69():
                                                    with _roots.heap.statement_context:
                                                        value_70 = local_t2p_l14717_b7bcb63983_64.get()
                                                        _roots.operands[-1].append(value_70)
                                                        value_71 = _storage._read_tag_37f69ecb266d05(value_70, _roots.operands[-1])
                                                        value_72 = value_71 == 6
                                                        value_73 = value_72
                                                        if not value_72:
                                                            value_74 = local_t2p_l14717_b7bcb63983_64.get()
                                                            _roots.operands[-1].append(value_74)
                                                            value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                                                            _roots.operands[-1].append(value_75)
                                                            value_76 = _Cell(value_75)
                                                            _roots.operands[-1].append(value_76)
                                                            value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsIsCallable_82558____47860dcfcd(state, value_76)
                                                            value_73 = value_77
                                                        if value_73:
                                                            with _roots.heap.statement_context:
                                                                value_78 = _Cell("t2p: writeFile binary/iterable values are not admitted")
                                                                _roots.operands[-1].append(value_78)
                                                                value_79 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_78)
                                                                _roots.operands[-1].append(value_79)
                                                                raise _Return(value_79)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_80 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeErrorClass_85756____f26fb788ff(state)
                                                        _roots.operands[-1].append(value_80)
                                                        value_81 = _Cell(value_80)
                                                        _roots.operands[-1].append(value_81)
                                                        value_82 = _Cell("ERR_INVALID_ARG_TYPE")
                                                        _roots.operands[-1].append(value_82)
                                                        value_83 = local_t2p_l14717_b7bcb63983_64.get()
                                                        _roots.operands[-1].append(value_83)
                                                        value_84 = _storage._copy_37f69ecb266d05(value_83, False)
                                                        _roots.operands[-1].append(value_84)
                                                        value_85 = _Cell(value_84)
                                                        _roots.operands[-1].append(value_85)
                                                        value_86 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeReceived_364_3491d9f5e4(state, value_85)
                                                        value_87 = "The \"data\" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received " + value_86
                                                        value_88 = value_87 + ""
                                                        value_89 = _Cell(value_88)
                                                        _roots.operands[-1].append(value_89)
                                                        value_90 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_81, value_82, value_89)
                                                        _roots.operands[-1].append(value_90)
                                                        value_91 = _Cell(value_90)
                                                        _roots.operands[-1].append(value_91)
                                                        value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_91)
                                                        _roots.operands[-1].append(value_92)
                                                value_69()
                                            else:
                                                def value_93():
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l14711_6e88de808b_15.get()
                                                        _roots.operands[-1].append(value_94)
                                                        value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                                        _roots.operands[-1].append(value_95)
                                                        value_96 = _Cell(value_95)
                                                        _roots.operands[-1].append(value_96)
                                                        value_97 = _Cell("encoding")
                                                        _roots.operands[-1].append(value_97)
                                                        value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_96, value_97)
                                                        _roots.operands[-1].append(value_98)
                                                        value_99 = _Cell(value_98)
                                                        _roots.operands[-1].append(value_99)
                                                        value_100 = unit_898a9f7f16b7.fn_t2p_rt_node_write_options_ts_nodeWriteEn_3b08667979(state, value_99)
                                                    with _roots.heap.statement_context:
                                                        value_101 = local_t2p_l14717_b7bcb63983_64.get()
                                                        _roots.operands[-1].append(value_101)
                                                        if value_101.tag != 4:
                                                            raise PortableFault(1, None)
                                                        value_102 = value_101._read(0)
                                                        value_103 = _Cell(value_102)
                                                        _roots.operands[-1].append(value_103)
                                                        value_104 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Encode_481____ec1ff279ca(state, value_103)
                                                        _roots.operands[-1].append(value_104)
                                                        local_t2p_l14716_63d615b1a8_58.value = value_104
                                                value_93()
                                        with _roots.heap.statement_context:
                                            value_105 = local_t2p_l14711_6e88de808b_15.get()
                                            _roots.operands[-1].append(value_105)
                                            value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                            _roots.operands[-1].append(value_106)
                                            value_107 = _Cell(value_106)
                                            _roots.operands[-1].append(value_107)
                                            value_108 = _Cell("signal")
                                            _roots.operands[-1].append(value_108)
                                            value_109 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_107, value_108)
                                            _roots.operands[-1].append(value_109)
                                            value_110 = _Cell(value_109)
                                            _roots.operands[-1].append(value_110)
                                            value_111 = unit_898a9f7f16b7.fn_t2p_rt_node_write_options_ts_nodeWriteSi_e4e176ef68(state, value_110)
                                        with _roots.heap.statement_context:
                                            value_112 = local_t2p_l14711_6e88de808b_15.get()
                                            _roots.operands[-1].append(value_112)
                                            value_113 = _storage._copy_37f69ecb266d05(value_112, False)
                                            _roots.operands[-1].append(value_113)
                                            value_114 = _Cell(value_113)
                                            _roots.operands[-1].append(value_114)
                                            value_115 = _Cell("signal")
                                            _roots.operands[-1].append(value_115)
                                            value_116 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_114, value_115)
                                            _roots.operands[-1].append(value_116)
                                            value_117 = _Cell(value_116)
                                            _roots.operands[-1].append(value_117)
                                            value_118 = unit_898a9f7f16b7.fn_t2p_rt_node_write_options_ts_nodeWriteSi_e4e176ef68(state, value_117)
                                        with _roots.heap.statement_context:
                                            value_119 = local_t2p_l14711_6e88de808b_15.get()
                                            _roots.operands[-1].append(value_119)
                                            value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                                            _roots.operands[-1].append(value_120)
                                            value_121 = _Cell(value_120)
                                            _roots.operands[-1].append(value_121)
                                            value_122 = _Cell("mode")
                                            _roots.operands[-1].append(value_122)
                                            value_123 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_121, value_122)
                                            _roots.operands[-1].append(value_123)
                                            local_t2p_l14713_9dd4af0fa5_21.value = _storage._store_37f69ecb266d05(local_t2p_l14713_9dd4af0fa5_21.value, value_123)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_124():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_125 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(0.0, 0.0)
                                                    local_t2p_l14718_aa169fabac_125 = _roots.bind(_Cell(value_125))
                                                finally:
                                                    _roots.heap.poll()
                                                value_127 = _roots.keep(local_t2p_l14718_aa169fabac_125)
                                                value_128 = _roots.keep(value_127)
                                            return value_128
                                        value_129 = _roots.keep(value_124())
                                        value_130 = local_t2p_l14707_810dab56bd_0.get()
                                        value_131 = local_t2p_l14716_63d615b1a8_58.get()
                                        _roots.operands[-1].append(value_131)
                                        value_132 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decoder_564____5e2457179a(state)
                                        _roots.operands[-1].append(value_132)
                                        value_133 = unit_d6b98c02d7a7.fn_t2p_rt_promise_ts_jsPromiseCapability_12_c24e1daa11(state)
                                        _roots.operands[-1].append(value_133)
                                        value_134 = _roots.keep(Type_t2p_rt_node_fileapi_ts_FileState_1386____2812117014(value_129, "", value_130, value_131, 0.0, 0.0, 0.0, 0.0, "", value_132, value_133))
                                        local_t2p_l14719_7322c72666_134 = _roots.bind(_Cell(value_134))
                                    value_136 = _roots.keep(local_t2p_l14719_7322c72666_134)
                                    value_137 = _roots.keep(value_136)
                                local_t2p_l14720_7041ea5974_137 = _roots.bind(_Cell(value_137))
                            try:
                                value_139 = local_t2p_l14711_6e88de808b_15.get()
                                value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                                local_t2p_l14721_17a1dfbbc1_140 = _roots.bind(_Cell(value_140))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_142 = local_t2p_l14720_7041ea5974_137.get()
                                _roots.operands[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _roots.operands[-1].append(value_143)
                                value_144 = local_t2p_l14708_718685fe9b_1.get()
                                _roots.operands[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _roots.operands[-1].append(value_145)
                                value_146 = _Cell(0.0)
                                _roots.operands[-1].append(value_146)
                                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_145, value_146)
                                _roots.operands[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _roots.operands[-1].append(value_148)
                                value_149 = local_t2p_l14712_e435178f96_18.get()
                                _roots.operands[-1].append(value_149)
                                value_150 = _storage._copy_37f69ecb266d05(value_149, False)
                                _roots.operands[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _roots.operands[-1].append(value_151)
                                value_152 = local_t2p_l14713_9dd4af0fa5_21.get()
                                _roots.operands[-1].append(value_152)
                                value_153 = _storage._copy_37f69ecb266d05(value_152, False)
                                _roots.operands[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _roots.operands[-1].append(value_154)
                                value_155 = fn_t2p_rt_node_fileapi_ts_openState_7972____349dc66ff7(state, value_143, value_148, value_151, value_154)
                                _roots.operands[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _roots.operands[-1].append(value_156)
                                value_157 = local_t2p_l14707_810dab56bd_0.get()
                                value_158 = _Cell(value_157)
                                _roots.operands[-1].append(value_158)
                                value_159 = local_t2p_l14709_dc1ed8ee0b_3.get()
                                _roots.operands[-1].append(value_159)
                                value_160 = _Cell(value_159)
                                _roots.operands[-1].append(value_160)
                                value_161 = local_t2p_l14720_7041ea5974_137.get()
                                _roots.operands[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _roots.operands[-1].append(value_162)
                                value_163 = local_t2p_l14721_17a1dfbbc1_140.get()
                                _roots.operands[-1].append(value_163)
                                value_164 = _storage._copy_37f69ecb266d05(value_163, False)
                                _roots.operands[-1].append(value_164)
                                value_165 = _Cell(value_164)
                                _roots.operands[-1].append(value_165)
                                def value_166(capture0, capture1, capture2, capture3):
                                    def invoke(argument4):
                                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_103_d1fe78cab9(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                                    def clone():
                                        value_167 = capture0.get()
                                        value_168 = _Cell(value_167)
                                        value_169 = capture1.get()
                                        value_170 = _Cell(value_169)
                                        value_171 = capture2.get()
                                        value_172 = _Cell(value_171)
                                        value_173 = capture3.get()
                                        value_174 = _storage._copy_37f69ecb266d05(value_173, True)
                                        value_175 = _Cell(value_174)
                                        return value_166(value_168, value_170, value_172, value_175)
                                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_103_d1fe78cab9, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_103_d1fe78cab9), (state, capture0, capture1, capture2, capture3,))
                                value_176 = _roots.keep(value_166(value_158, value_160, value_162, value_165))
                                value_177 = _Cell(value_176)
                                _roots.operands[-1].append(value_177)
                                value_178 = local_t2p_l14709_dc1ed8ee0b_3.get()
                                _roots.operands[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _roots.operands[-1].append(value_179)
                                def value_180(capture0):
                                    def invoke(argument1):
                                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_109_bbaa45f653(state, capture0, _Cell(argument1))
                                    def clone():
                                        value_181 = capture0.get()
                                        value_182 = _Cell(value_181)
                                        return value_180(value_182)
                                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_109_bbaa45f653, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_109_bbaa45f653), (state, capture0,))
                                value_183 = _roots.keep(value_180(value_179))
                                value_184 = _Cell(value_183)
                                _roots.operands[-1].append(value_184)
                                value_185 = fn_t2p_rt_node_fileapi_ts_awaitValue_2092___32b6bcaaa1(state, value_156, value_177, value_184)
                    except _Thrown as value_6:
                        if value_6.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l14722_fdd265bcbe_185 = _roots.bind(_Cell(value_6.value))
                                with _roots.heap.statement_context:
                                    value_187 = local_t2p_l14709_dc1ed8ee0b_3.get()
                                    _roots.operands[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _roots.operands[-1].append(value_188)
                                    value_189 = local_t2p_l14722_fdd265bcbe_185.get()
                                    _roots.operands[-1].append(value_189)
                                    value_190 = _storage._copy_37f69ecb266d05(value_189, False)
                                    _roots.operands[-1].append(value_190)
                                    value_191 = _Cell(value_190)
                                    _roots.operands[-1].append(value_191)
                                    value_192 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_188, value_191)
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
                value_193 = local_t2p_l14709_dc1ed8ee0b_3.get()
                _roots.operands[-1].append(value_193)
                if value_193 is None:
                    raise PortableFault(1, None)
                value_194 = value_193.get()
                _roots.operands[-1].append(value_194)
                value_195 = (value_194._fields[0].get() if value_194._addressed & (1 << 0) else value_194._fields[0])
                _roots.operands[-1].append(value_195)
                value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                _roots.operands[-1].append(value_196)
                raise _Return(value_196)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_167_5cec608b47 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_167_5cec608b47(state, local_t2p_l14723_64568e2a1a_0, local_t2p_l14724_afa0db2a25_1, local_t2p_l14725_8ff36c512f_2):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_167_5cec608b47"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_167_5cec608b47, unit_978244ecfe9e
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_167_5cec608b47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_167_5cec608b47 = True
    with state._heap.frame(state, (local_t2p_l14723_64568e2a1a_0, local_t2p_l14724_afa0db2a25_1, local_t2p_l14725_8ff36c512f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14723_64568e2a1a_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l14725_8ff36c512f_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                if value_4 is None:
                    raise PortableFault(1, None)
                value_9 = value_4.invoke(value_8)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_204_45e7599e28 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_204_45e7599e28(state, local_t2p_l14726_0542a9a680_0):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_204_45e7599e28"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_204_45e7599e28, unit_ac73ed8aef22
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_204_45e7599e28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_204_45e7599e28 = True
    with state._heap.frame(state, (local_t2p_l14726_0542a9a680_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14726_0542a9a680_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsThrow_87480____9f9728c98f(state, value_4)
                _roots.operands[-1].append(value_5)
                _roots.operands[0].append(value_5)
                return value_5
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_345_eb6a993217 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_345_eb6a993217(state, local_t2p_l14727_b3a530012a_0, local_t2p_l14728_f18b852670_1) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_345_eb6a993217"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_345_eb6a993217, unit_17d8b380b5d6, unit_73e301235121, unit_767dd32693a4, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_345_eb6a993217:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_345_eb6a993217 = True
    with state._heap.frame(state, (local_t2p_l14727_b3a530012a_0, local_t2p_l14728_f18b852670_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14728_f18b852670_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_8960f54cd5(state, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l14729_3d625c33b7_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l14729_3d625c33b7_5.get()
                _roots.operands[-1].append(value_7)
                if value_7 is None:
                    raise PortableFault(1, None)
                value_8 = value_7.get()
                _roots.operands[-1].append(value_8)
                value_9 = (value_8._fields[0].get() if value_8._addressed & (1 << 0) else value_8._fields[0])
                value_10 = _roots.keep(not (value_9))
                if value_10:
                    with _roots.heap.statement_context:
                        value_11 = _Cell("t2p: close completion is not ready")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_11)
                        _roots.operands[-1].append(value_12)
                else:
                    pass
            with _roots.heap.statement_context:
                value_13 = local_t2p_l14729_3d625c33b7_5.get()
                _roots.operands[-1].append(value_13)
                if value_13 is None:
                    raise PortableFault(1, None)
                value_14 = value_13.get()
                _roots.operands[-1].append(value_14)
                value_15 = (value_14._fields[1].get() if value_14._addressed & (1 << 1) else value_14._fields[1])
                value_16 = value_15 == ""
                if value_16:
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l14727_b3a530012a_0.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, value_18, value_20)
                else:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l14727_b3a530012a_0.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = local_t2p_l14729_3d625c33b7_5.get()
                        _roots.operands[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = (value_25._fields[1].get() if value_25._addressed & (1 << 1) else value_25._fields[1])
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell("")
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell("close")
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(False)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7(state, value_27, value_28, value_29, value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_23, value_32)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_401_b8d1d9f9c6 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_401_b8d1d9f9c6(state, local_t2p_l14730_c55b2289dc_0):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_401_b8d1d9f9c6"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_401_b8d1d9f9c6, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_401_b8d1d9f9c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_401_b8d1d9f9c6 = True
    with state._heap.frame(state, (local_t2p_l14730_c55b2289dc_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_2)
                _roots.operands[0].append(value_2)
                return value_2
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_438_15ad65f603(state, local_t2p_l14731_fa9e377608_0, local_t2p_l14732_babac05c8c_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_438_15ad65f603"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_3 = local_t2p_l14731_fa9e377608_0.get()
            value_4 = _storage._copy_37f69ecb266d05(value_3, False)
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14731_fa9e377608_0, local_t2p_l14732_babac05c8c_1, _leaf_result))

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_431_8b737c869c = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_431_8b737c869c(state, local_t2p_l14733_e7391c8947_0, local_t2p_l14734_d538052c38_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_431_8b737c869c"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_431_8b737c869c, unit_1939b7e81368, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_431_8b737c869c:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_431_8b737c869c = True
    with state._heap.frame(state, (local_t2p_l14733_e7391c8947_0, local_t2p_l14734_d538052c38_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14733_e7391c8947_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_node_fileapi_ts_close_3278____f2db0e623c(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14734_d538052c38_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_438_15ad65f603(state, capture0, _Cell(argument1))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, True)
                        value_13 = _Cell(value_12)
                        return value_10(value_13)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_438_15ad65f603, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_438_15ad65f603), (state, capture0,))
                value_14 = _roots.keep(value_10(value_9))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0(state, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_1bcc4940ce(state, value_6, value_17, value_19)
                _roots.operands[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_451_aed7c0269b = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_451_aed7c0269b(state, local_t2p_l14735_60277f9572_0, local_t2p_l14736_5430557295_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_451_aed7c0269b"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_451_aed7c0269b, unit_314b80af8b0c
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_451_aed7c0269b:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_451_aed7c0269b = True
    with state._heap.frame(state, (local_t2p_l14735_60277f9572_0, local_t2p_l14736_5430557295_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14735_60277f9572_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_314b80af8b0c.fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_4201d4c04a(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_458_e954fd61d7 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_458_e954fd61d7(state, local_t2p_l14737_70ca047996_0, local_t2p_l14738_386b791d2e_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_458_e954fd61d7"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_458_e954fd61d7, unit_314b80af8b0c
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_458_e954fd61d7:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_5 as unit_314b80af8b0c
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_458_e954fd61d7 = True
    with state._heap.frame(state, (local_t2p_l14737_70ca047996_0, local_t2p_l14738_386b791d2e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14738_386b791d2e_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l14737_70ca047996_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = fn_t2p_rt_node_fileapi_ts_aggregate_3031____f0bcbdba4c(state, value_5, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_314b80af8b0c.fn_t2p_rt_promise_ts_jsPromiseRejectIntrins_4201d4c04a(state, value_10)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_444_c9da1444e9 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_444_c9da1444e9(state, local_t2p_l14739_53e2bb35e3_0, local_t2p_l14740_3a8a6c827d_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_444_c9da1444e9"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_444_c9da1444e9, unit_1939b7e81368
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_444_c9da1444e9:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_1 as unit_1939b7e81368
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_444_c9da1444e9 = True
    with state._heap.frame(state, (local_t2p_l14739_53e2bb35e3_0, local_t2p_l14740_3a8a6c827d_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14739_53e2bb35e3_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = fn_t2p_rt_node_fileapi_ts_close_3278____f2db0e623c(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14740_3a8a6c827d_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_451_aed7c0269b(state, capture0, _Cell(argument1))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _storage._copy_37f69ecb266d05(value_11, True)
                        value_13 = _Cell(value_12)
                        return value_10(value_13)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_451_aed7c0269b, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_451_aed7c0269b), (state, capture0,))
                value_14 = _roots.keep(value_10(value_9))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0(state, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l14740_3a8a6c827d_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0):
                    def invoke(argument1):
                        return fn_t2p_rt_node_fileapi_ts_t2p_static_fn_458_e954fd61d7(state, capture0, _Cell(argument1))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_37f69ecb266d05(value_22, True)
                        value_24 = _Cell(value_23)
                        return value_21(value_24)
                    return _Function(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_458_e954fd61d7, invoke, clone, state._function_code(fn_t2p_rt_node_fileapi_ts_t2p_static_fn_458_e954fd61d7), (state, capture0,))
                value_25 = _roots.keep(value_21(value_20))
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = fn_t2p_rt_node_fileapi_ts_callback_1590____ecbf6f64e0(state, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_1939b7e81368.fn_t2p_rt_promise_ts_jsPromiseThenIntrinsic_1bcc4940ce(state, value_6, value_17, value_28)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_494_2d052fd1cf = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_494_2d052fd1cf(state, local_t2p_l14741_4475491b3f_0, local_t2p_l14742_a45a177412_1, local_t2p_l14743_4fef6b286d_2) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_494_2d052fd1cf"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_494_2d052fd1cf, unit_17d8b380b5d6, unit_73e301235121, unit_767dd32693a4, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_494_2d052fd1cf:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_494_2d052fd1cf = True
    with state._heap.frame(state, (local_t2p_l14741_4475491b3f_0, local_t2p_l14742_a45a177412_1, local_t2p_l14743_4fef6b286d_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14742_a45a177412_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_fb7e9577db(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l14744_754a77b15d_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l14744_754a77b15d_6.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = _roots.keep(not (value_10))
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("t2p: read completion is not ready")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _roots.operands[-1].append(value_13)
                else:
                    pass
            try:
                value_14 = local_t2p_l14743_4fef6b286d_2.get()
                value_15 = local_t2p_l14744_754a77b15d_6.get()
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                value_17 = (value_16._fields[9].get() if value_16._addressed & (1 << 9) else value_16._fields[9])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_14.value = value_17
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_18 = local_t2p_l14744_754a77b15d_6.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                value_21 = value_20 == ""
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l14741_4475491b3f_0.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, value_23, value_25)
                else:
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l14741_4475491b3f_0.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l14744_754a77b15d_6.get()
                        _roots.operands[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell("")
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell("read")
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(False)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7(state, value_32, value_33, value_34, value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_28, value_37)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_524_621ea3c60d = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_524_621ea3c60d(state, local_t2p_l14745_7b4248aa19_0, local_t2p_l14746_23e3d7c581_1, local_t2p_l14747_1e4be31a00_2):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_524_621ea3c60d"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_524_621ea3c60d, unit_8216e04c66d9, unit_8bbb157562b1, unit_a3f5c78ce292
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_524_621ea3c60d:
        from pcc_js.runtime.units.runtime_source import utf8_0ab311d944 as unit_8216e04c66d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_524_621ea3c60d = True
    with state._heap.frame(state, (local_t2p_l14745_7b4248aa19_0, local_t2p_l14746_23e3d7c581_1, local_t2p_l14747_1e4be31a00_2,)) as _roots:
        try:
            try:
                value_4 = local_t2p_l14746_23e3d7c581_1.get()
                if value_4 is None:
                    raise PortableFault(1, None)
                value_5 = value_4.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = len(value_6.cells)
                value_8 = int(value_7) & ((1 << 64) - 1)
                value_9 = float(value_8)
                local_t2p_l14748_ef6eeab172_9 = value_9
            finally:
                _roots.heap.poll()
            try:
                value_11 = None
                try:
                    value_13 = local_t2p_l14745_7b4248aa19_0.get()
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = local_t2p_l14745_7b4248aa19_0.get()
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = (value_17._fields[7].get() if value_17._addressed & (1 << 7) else value_17._fields[7])
                value_19 = local_t2p_l14748_ef6eeab172_9
                value_20 = value_18 + value_19
                if value_11 is not None:
                    raise value_11
                value_12._cell(7).value = value_20
            finally:
                _roots.heap.poll()
            try:
                value_21 = local_t2p_l14748_ef6eeab172_9
                value_22 = value_21 == 0.0
                value_23 = value_22
                if not value_22:
                    value_24 = local_t2p_l14745_7b4248aa19_0.get()
                    if value_24 is None:
                        raise PortableFault(1, None)
                    value_25 = value_24.get()
                    value_26 = (value_25._fields[7].get() if value_25._addressed & (1 << 7) else value_25._fields[7])
                    value_27 = local_t2p_l14745_7b4248aa19_0.get()
                    if value_27 is None:
                        raise PortableFault(1, None)
                    value_28 = value_27.get()
                    value_29 = (value_28._fields[5].get() if value_28._addressed & (1 << 5) else value_28._fields[5])
                    value_30 = value_26 == value_29
                    value_23 = value_30
                value_31 = value_23
                if not value_23:
                    value_32 = local_t2p_l14748_ef6eeab172_9
                    value_33 = local_t2p_l14745_7b4248aa19_0.get()
                    if value_33 is None:
                        raise PortableFault(1, None)
                    value_34 = value_33.get()
                    value_35 = (value_34._fields[6].get() if value_34._addressed & (1 << 6) else value_34._fields[6])
                    value_36 = value_32 != value_35
                    value_37 = value_36
                    if value_36:
                        value_38 = local_t2p_l14745_7b4248aa19_0.get()
                        if value_38 is None:
                            raise PortableFault(1, None)
                        value_39 = value_38.get()
                        value_40 = (value_39._fields[5].get() if value_39._addressed & (1 << 5) else value_39._fields[5])
                        value_41 = value_40 != 0.0
                        value_37 = value_41
                    value_31 = value_37
                local_t2p_l14749_a3822dafa5_41 = value_31
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                value_43 = _roots.keep(None)
                try:
                    value_45 = local_t2p_l14745_7b4248aa19_0.get()
                    _roots.operands[-1].append(value_45)
                    if value_45 is None:
                        raise PortableFault(1, None)
                    value_46 = value_45.get()
                    _roots.operands[-1].append(value_46)
                    value_44 = value_46
                except PortableFault as value_47:
                    value_43 = value_47
                    value_44 = None
                value_48 = local_t2p_l14745_7b4248aa19_0.get()
                _roots.operands[-1].append(value_48)
                if value_48 is None:
                    raise PortableFault(1, None)
                value_49 = value_48.get()
                _roots.operands[-1].append(value_49)
                value_50 = (value_49._fields[8].get() if value_49._addressed & (1 << 8) else value_49._fields[8])
                value_51 = local_t2p_l14745_7b4248aa19_0.get()
                _roots.operands[-1].append(value_51)
                if value_51 is None:
                    raise PortableFault(1, None)
                value_52 = value_51.get()
                _roots.operands[-1].append(value_52)
                value_53 = (value_52._fields[9].get() if value_52._addressed & (1 << 9) else value_52._fields[9])
                _roots.operands[-1].append(value_53)
                value_54 = _Cell(value_53)
                _roots.operands[-1].append(value_54)
                value_55 = local_t2p_l14746_23e3d7c581_1.get()
                _roots.operands[-1].append(value_55)
                if value_55 is None:
                    raise PortableFault(1, None)
                value_56 = value_55.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = local_t2p_l14749_a3822dafa5_41
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_8216e04c66d9.fn_t2p_rt_utf8_ts_utf8Decode_828____e1d02553a9(state, value_54, value_57, value_59)
                value_61 = value_50 + value_60
                if value_43 is not None:
                    raise value_43
                value_44._cell(8).value = value_61
            with _roots.heap.statement_context:
                value_62 = local_t2p_l14749_a3822dafa5_41
                if value_62:
                    with _roots.heap.statement_context:
                        value_63 = local_t2p_l14745_7b4248aa19_0.get()
                        _roots.operands[-1].append(value_63)
                        if value_63 is None:
                            raise PortableFault(1, None)
                        value_64 = value_63.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = (value_64._fields[10].get() if value_64._addressed & (1 << 10) else value_64._fields[10])
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = local_t2p_l14745_7b4248aa19_0.get()
                        _roots.operands[-1].append(value_67)
                        if value_67 is None:
                            raise PortableFault(1, None)
                        value_68 = value_67.get()
                        _roots.operands[-1].append(value_68)
                        value_69 = (value_68._fields[8].get() if value_68._addressed & (1 << 8) else value_68._fields[8])
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsString_13324____0552126cf9(state, value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, value_66, value_72)
                else:
                    with _roots.heap.statement_context:
                        value_74 = local_t2p_l14745_7b4248aa19_0.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = fn_t2p_rt_node_fileapi_ts_readChunk_4726____cd873aaeef(state, value_75)
            with _roots.heap.statement_context:
                value_77 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_77)
                _roots.operands[0].append(value_77)
                return value_77
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_556_aa0a43a956 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_556_aa0a43a956(state, local_t2p_l14750_d85ca3879b_0, local_t2p_l14751_19b0b95e78_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_556_aa0a43a956"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_556_aa0a43a956, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_556_aa0a43a956:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_556_aa0a43a956 = True
    with state._heap.frame(state, (local_t2p_l14750_d85ca3879b_0, local_t2p_l14751_19b0b95e78_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14750_d85ca3879b_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14751_19b0b95e78_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_6, value_9)
            with _roots.heap.statement_context:
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_581_05eb79f529 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_581_05eb79f529(state, local_t2p_l14752_85a87a405b_0, local_t2p_l14753_789acbcb24_1, local_t2p_l14754_9af514de71_2) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_581_05eb79f529"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_581_05eb79f529, unit_17d8b380b5d6, unit_73e301235121, unit_767dd32693a4, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_581_05eb79f529:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_581_05eb79f529 = True
    with state._heap.frame(state, (local_t2p_l14752_85a87a405b_0, local_t2p_l14753_789acbcb24_1, local_t2p_l14754_9af514de71_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14753_789acbcb24_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_aed82b1e04(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l14755_008b7633df_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l14755_008b7633df_6.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = _roots.keep(not (value_10))
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("t2p: fstat completion is not ready")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _roots.operands[-1].append(value_13)
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l14754_9af514de71_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l14755_008b7633df_6.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[9].get() if value_16._addressed & (1 << 9) else value_16._fields[9])
                if value_17:
                    value_19 = local_t2p_l14755_008b7633df_6.get()
                    _roots.operands[-1].append(value_19)
                    if value_19 is None:
                        raise PortableFault(1, None)
                    value_20 = value_19.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = (value_20._fields[3].get() if value_20._addressed & (1 << 3) else value_20._fields[3])
                    value_18 = value_21
                else:
                    value_18 = 0.0
                if value_14 is None:
                    raise PortableFault(1, None)
                value_14.value = value_18
            with _roots.heap.statement_context:
                value_22 = local_t2p_l14755_008b7633df_6.get()
                _roots.operands[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _roots.operands[-1].append(value_23)
                value_24 = (value_23._fields[1].get() if value_23._addressed & (1 << 1) else value_23._fields[1])
                value_25 = value_24 == ""
                if value_25:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l14752_85a87a405b_0.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, value_27, value_29)
                else:
                    with _roots.heap.statement_context:
                        value_31 = local_t2p_l14752_85a87a405b_0.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = local_t2p_l14755_008b7633df_6.get()
                        _roots.operands[-1].append(value_33)
                        if value_33 is None:
                            raise PortableFault(1, None)
                        value_34 = value_33.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = (value_34._fields[1].get() if value_34._addressed & (1 << 1) else value_34._fields[1])
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell("")
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell("fstat")
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(False)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7(state, value_36, value_37, value_38, value_39)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_32, value_41)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_614_5063120aa9 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_614_5063120aa9(state, local_t2p_l14756_380ad7cead_0, local_t2p_l14757_4a470d53ed_1, local_t2p_l14758_3beb823ba5_2):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_614_5063120aa9"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_614_5063120aa9, unit_4d89f1d7a209, unit_8bbb157562b1, unit_b469c5e5fcf3
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_614_5063120aa9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_614_5063120aa9 = True
    with state._heap.frame(state, (local_t2p_l14756_380ad7cead_0, local_t2p_l14757_4a470d53ed_1, local_t2p_l14758_3beb823ba5_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = _roots.keep(None)
                try:
                    value_6 = local_t2p_l14756_380ad7cead_0.get()
                    _roots.operands[-1].append(value_6)
                    if value_6 is None:
                        raise PortableFault(1, None)
                    value_7 = value_6.get()
                    _roots.operands[-1].append(value_7)
                    value_5 = value_7
                except PortableFault as value_8:
                    value_4 = value_8
                    value_5 = None
                value_9 = local_t2p_l14757_4a470d53ed_1.get()
                _roots.operands[-1].append(value_9)
                if value_9 is None:
                    raise PortableFault(1, None)
                value_10 = value_9.get()
                if value_4 is not None:
                    raise value_4
                value_5._cell(5).value = value_10
            with _roots.heap.statement_context:
                value_11 = _roots.keep(None)
                try:
                    value_13 = local_t2p_l14756_380ad7cead_0.get()
                    _roots.operands[-1].append(value_13)
                    if value_13 is None:
                        raise PortableFault(1, None)
                    value_14 = value_13.get()
                    _roots.operands[-1].append(value_14)
                    value_12 = value_14
                except PortableFault as value_15:
                    value_11 = value_15
                    value_12 = None
                value_16 = local_t2p_l14757_4a470d53ed_1.get()
                _roots.operands[-1].append(value_16)
                if value_16 is None:
                    raise PortableFault(1, None)
                value_17 = value_16.get()
                value_18 = value_17 == 0.0
                if value_18:
                    value_19 = 65536.0
                else:
                    value_20 = local_t2p_l14757_4a470d53ed_1.get()
                    _roots.operands[-1].append(value_20)
                    if value_20 is None:
                        raise PortableFault(1, None)
                    value_21 = value_20.get()
                    value_22 = value_21 < 524288.0
                    if value_22:
                        value_24 = local_t2p_l14757_4a470d53ed_1.get()
                        _roots.operands[-1].append(value_24)
                        if value_24 is None:
                            raise PortableFault(1, None)
                        value_25 = value_24.get()
                        value_23 = value_25
                    else:
                        value_23 = 524288.0
                    value_19 = value_23
                if value_11 is not None:
                    raise value_11
                value_12._cell(6).value = value_19
            with _roots.heap.statement_context:
                value_26 = local_t2p_l14757_4a470d53ed_1.get()
                _roots.operands[-1].append(value_26)
                if value_26 is None:
                    raise PortableFault(1, None)
                value_27 = value_26.get()
                value_28 = value_27 > 2147483647.0
                if value_28:
                    with _roots.heap.statement_context:
                        value_29 = local_t2p_l14756_380ad7cead_0.get()
                        _roots.operands[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = (value_30._fields[10].get() if value_30._addressed & (1 << 10) else value_30._fields[10])
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsRangeErrorClass_86024___c8e3e96466(state)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell("ERR_FS_FILE_TOO_LARGE")
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_36 = local_t2p_l14757_4a470d53ed_1.get()
                                _roots.operands[-1].append(value_36)
                                if value_36 is None:
                                    raise PortableFault(1, None)
                                value_37 = value_36.get()
                                local_t2p_l14759_c467954f8b_37 = value_37
                            value_39 = local_t2p_l14759_c467954f8b_37
                            value_40 = value_39 == 0.0
                            if value_40:
                                value_41 = "0"
                            else:
                                value_42 = local_t2p_l14759_c467954f8b_37
                                value_43 = _roots.keep(_t2p_float_text(value_42, 64, "Decimal"))
                                value_41 = value_43
                            value_44 = _roots.keep(value_41)
                        value_45 = "File size (" + value_44
                        value_46 = value_45 + ") is greater than 2 GiB"
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_jsNodeError_858____d6700342e6(state, value_34, value_35, value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_32, value_49)
                    with _roots.heap.statement_context:
                        value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_51)
                        _roots.operands[0].append(value_51)
                        return value_51
                else:
                    pass
            with _roots.heap.statement_context:
                value_52 = local_t2p_l14756_380ad7cead_0.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = fn_t2p_rt_node_fileapi_ts_readChunk_4726____cd873aaeef(state, value_53)
            with _roots.heap.statement_context:
                value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_55)
                _roots.operands[0].append(value_55)
                return value_55
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_645_4903df10f6 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_645_4903df10f6(state, local_t2p_l14760_922bb85f19_0, local_t2p_l14761_f12b0048a1_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_645_4903df10f6"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_645_4903df10f6, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_645_4903df10f6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_645_4903df10f6 = True
    with state._heap.frame(state, (local_t2p_l14760_922bb85f19_0, local_t2p_l14761_f12b0048a1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14760_922bb85f19_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14761_f12b0048a1_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_6, value_9)
            with _roots.heap.statement_context:
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_695_54565856c8 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_695_54565856c8(state, local_t2p_l14762_495f80c88b_0, local_t2p_l14763_35af51142a_1, local_t2p_l14764_0b2e11c787_2) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_695_54565856c8"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_695_54565856c8, unit_17d8b380b5d6, unit_73e301235121, unit_767dd32693a4, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_695_54565856c8:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_695_54565856c8 = True
    with state._heap.frame(state, (local_t2p_l14762_495f80c88b_0, local_t2p_l14763_35af51142a_1, local_t2p_l14764_0b2e11c787_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14763_35af51142a_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_8960f54cd5(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l14765_d1f45233ee_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l14765_d1f45233ee_6.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = _roots.keep(not (value_10))
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("t2p: write completion is not ready")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _roots.operands[-1].append(value_13)
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l14764_0b2e11c787_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l14765_d1f45233ee_6.get()
                _roots.operands[-1].append(value_15)
                if value_15 is None:
                    raise PortableFault(1, None)
                value_16 = value_15.get()
                _roots.operands[-1].append(value_16)
                value_17 = (value_16._fields[3].get() if value_16._addressed & (1 << 3) else value_16._fields[3])
                if value_14 is None:
                    raise PortableFault(1, None)
                value_14.value = value_17
            with _roots.heap.statement_context:
                value_18 = local_t2p_l14765_d1f45233ee_6.get()
                _roots.operands[-1].append(value_18)
                if value_18 is None:
                    raise PortableFault(1, None)
                value_19 = value_18.get()
                _roots.operands[-1].append(value_19)
                value_20 = (value_19._fields[1].get() if value_19._addressed & (1 << 1) else value_19._fields[1])
                value_21 = value_20 == ""
                if value_21:
                    with _roots.heap.statement_context:
                        value_22 = local_t2p_l14762_495f80c88b_0.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, value_23, value_25)
                else:
                    with _roots.heap.statement_context:
                        value_27 = local_t2p_l14762_495f80c88b_0.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = local_t2p_l14765_d1f45233ee_6.get()
                        _roots.operands[-1].append(value_29)
                        if value_29 is None:
                            raise PortableFault(1, None)
                        value_30 = value_29.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = (value_30._fields[1].get() if value_30._addressed & (1 << 1) else value_30._fields[1])
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell("")
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell("write")
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(False)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7(state, value_32, value_33, value_34, value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_28, value_37)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_736_6e311c7fea = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_736_6e311c7fea(state, local_t2p_l14766_0b4841e21e_0, local_t2p_l14767_80e04b0a12_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_736_6e311c7fea"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_736_6e311c7fea, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_736_6e311c7fea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_736_6e311c7fea = True
    with state._heap.frame(state, (local_t2p_l14766_0b4841e21e_0, local_t2p_l14767_80e04b0a12_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14766_0b4841e21e_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, value_4, value_6)
            with _roots.heap.statement_context:
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_744_f36a9b9e1e = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_744_f36a9b9e1e(state, local_t2p_l14768_6bb3158753_0, local_t2p_l14769_f974fbd393_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_744_f36a9b9e1e"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_744_f36a9b9e1e, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_744_f36a9b9e1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_744_f36a9b9e1e = True
    with state._heap.frame(state, (local_t2p_l14768_6bb3158753_0, local_t2p_l14769_f974fbd393_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14768_6bb3158753_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l14769_f974fbd393_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_4, value_7)
            with _roots.heap.statement_context:
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_754_c4dfeb55b7 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_754_c4dfeb55b7(state, local_t2p_l14770_99a6a90a89_0, local_t2p_l14771_2f670b0d36_1, local_t2p_l14772_84df4e7c61_2, local_t2p_l14773_52441b55dd_3):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_754_c4dfeb55b7"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_754_c4dfeb55b7, unit_73e301235121, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_754_c4dfeb55b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_754_c4dfeb55b7 = True
    with state._heap.frame(state, (local_t2p_l14770_99a6a90a89_0, local_t2p_l14771_2f670b0d36_1, local_t2p_l14772_84df4e7c61_2, local_t2p_l14773_52441b55dd_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14772_84df4e7c61_2.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = value_6 <= 0.0
                value_8 = value_7
                if not value_7:
                    value_9 = local_t2p_l14772_84df4e7c61_2.get()
                    _roots.operands[-1].append(value_9)
                    if value_9 is None:
                        raise PortableFault(1, None)
                    value_10 = value_9.get()
                    value_11 = local_t2p_l14771_2f670b0d36_1.get()
                    value_12 = value_10 > value_11
                    value_8 = value_12
                if value_8:
                    with _roots.heap.statement_context:
                        value_13 = _Cell("t2p: native write made invalid progress")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_13)
                        _roots.operands[-1].append(value_14)
                        _roots.operands[0].append(value_14)
                        return value_14
                else:
                    pass
            with _roots.heap.statement_context:
                value_15 = _roots.keep(None)
                try:
                    value_17 = local_t2p_l14770_99a6a90a89_0.get()
                    _roots.operands[-1].append(value_17)
                    if value_17 is None:
                        raise PortableFault(1, None)
                    value_18 = value_17.get()
                    _roots.operands[-1].append(value_18)
                    value_16 = value_18
                except PortableFault as value_19:
                    value_15 = value_19
                    value_16 = None
                value_20 = local_t2p_l14770_99a6a90a89_0.get()
                _roots.operands[-1].append(value_20)
                if value_20 is None:
                    raise PortableFault(1, None)
                value_21 = value_20.get()
                _roots.operands[-1].append(value_21)
                value_22 = (value_21._fields[4].get() if value_21._addressed & (1 << 4) else value_21._fields[4])
                value_23 = local_t2p_l14772_84df4e7c61_2.get()
                _roots.operands[-1].append(value_23)
                if value_23 is None:
                    raise PortableFault(1, None)
                value_24 = value_23.get()
                value_25 = value_22 + value_24
                if value_15 is not None:
                    raise value_15
                value_16._cell(4).value = value_25
            with _roots.heap.statement_context:
                value_26 = local_t2p_l14770_99a6a90a89_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = fn_t2p_rt_node_fileapi_ts_writeChunk_6542___611e3ba62a(state, value_27)
            with _roots.heap.statement_context:
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_772_9203985208 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_772_9203985208(state, local_t2p_l14774_aac882e38d_0, local_t2p_l14775_6393b576db_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_772_9203985208"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_772_9203985208, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_772_9203985208:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_772_9203985208 = True
    with state._heap.frame(state, (local_t2p_l14774_aac882e38d_0, local_t2p_l14775_6393b576db_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14774_aac882e38d_0.get()
                _roots.operands[-1].append(value_3)
                if value_3 is None:
                    raise PortableFault(1, None)
                value_4 = value_3.get()
                _roots.operands[-1].append(value_4)
                value_5 = (value_4._fields[10].get() if value_4._addressed & (1 << 10) else value_4._fields[10])
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l14775_6393b576db_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_6, value_9)
            with _roots.heap.statement_context:
                value_11 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_836_eefc492ce2 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_836_eefc492ce2(state, local_t2p_l14776_b76f83c7d5_0, local_t2p_l14777_2598c1e9f0_1, local_t2p_l14778_ef531e1f04_2) -> None:
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_836_eefc492ce2"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_836_eefc492ce2, unit_17d8b380b5d6, unit_73e301235121, unit_767dd32693a4, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_836_eefc492ce2:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_common_1eefaddf1a as unit_17d8b380b5d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import host_filesystem_0d23c7ba58 as unit_767dd32693a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_836_eefc492ce2 = True
    with state._heap.frame(state, (local_t2p_l14776_b76f83c7d5_0, local_t2p_l14777_2598c1e9f0_1, local_t2p_l14778_ef531e1f04_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14778_ef531e1f04_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_767dd32693a4.fn_t2p_rt_host_filesystem_ts_hostFilesystem_96279e0df2(state, value_5)
                _roots.operands[-1].append(value_6)
                local_t2p_l14779_e6d1050bfb_6 = _roots.bind(_Cell(value_6))
            with _roots.heap.statement_context:
                value_8 = local_t2p_l14779_e6d1050bfb_6.get()
                _roots.operands[-1].append(value_8)
                if value_8 is None:
                    raise PortableFault(1, None)
                value_9 = value_8.get()
                _roots.operands[-1].append(value_9)
                value_10 = (value_9._fields[0].get() if value_9._addressed & (1 << 0) else value_9._fields[0])
                value_11 = _roots.keep(not (value_10))
                if value_11:
                    with _roots.heap.statement_context:
                        value_12 = _Cell("t2p: open completion is not ready")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_12)
                        _roots.operands[-1].append(value_13)
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l14779_e6d1050bfb_6.get()
                _roots.operands[-1].append(value_14)
                if value_14 is None:
                    raise PortableFault(1, None)
                value_15 = value_14.get()
                _roots.operands[-1].append(value_15)
                value_16 = (value_15._fields[1].get() if value_15._addressed & (1 << 1) else value_15._fields[1])
                value_17 = value_16 == ""
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = _roots.keep(None)
                        try:
                            value_20 = local_t2p_l14776_b76f83c7d5_0.get()
                            _roots.operands[-1].append(value_20)
                            if value_20 is None:
                                raise PortableFault(1, None)
                            value_21 = value_20.get()
                            _roots.operands[-1].append(value_21)
                            value_19 = value_21
                        except PortableFault as value_22:
                            value_18 = value_22
                            value_19 = None
                        with _roots.heap.scope_context:
                            try:
                                value_23 = local_t2p_l14779_e6d1050bfb_6.get()
                                if value_23 is None:
                                    raise PortableFault(1, None)
                                value_24 = value_23.get()
                                value_25 = (value_24._fields[9].get() if value_24._addressed & (1 << 9) else value_24._fields[9])
                                value_26 = local_t2p_l14779_e6d1050bfb_6.get()
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                value_28 = (value_27._fields[10].get() if value_27._addressed & (1 << 10) else value_27._fields[10])
                                value_29 = unit_767dd32693a4.Type_t2p_rt_host_filesystem_ts_HostFilesystem_a8d3ba9b4d(value_25, value_28)
                                local_t2p_l14780_b4758cbcd5_29 = _roots.bind(_Cell(value_29))
                            finally:
                                _roots.heap.poll()
                            value_31 = _roots.keep(local_t2p_l14780_b4758cbcd5_29)
                            value_32 = _roots.keep(value_31)
                        if value_18 is not None:
                            raise value_18
                        value_19._cell(0).value = value_32
                    with _roots.heap.statement_context:
                        value_33 = local_t2p_l14777_2598c1e9f0_1.get()
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, value_34, value_36)
                else:
                    with _roots.heap.statement_context:
                        value_38 = local_t2p_l14777_2598c1e9f0_1.get()
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l14779_e6d1050bfb_6.get()
                        _roots.operands[-1].append(value_40)
                        if value_40 is None:
                            raise PortableFault(1, None)
                        value_41 = value_40.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = (value_41._fields[1].get() if value_41._addressed & (1 << 1) else value_41._fields[1])
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = local_t2p_l14776_b76f83c7d5_0.get()
                        _roots.operands[-1].append(value_44)
                        if value_44 is None:
                            raise PortableFault(1, None)
                        value_45 = value_44.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = (value_45._fields[1].get() if value_45._addressed & (1 << 1) else value_45._fields[1])
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell("open")
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(True)
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_17d8b380b5d6.fn_t2p_rt_node_filesystem_common_ts_nodeFil_58b90662c7(state, value_43, value_47, value_48, value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_39, value_51)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_870_05b5363754 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_870_05b5363754(state, local_t2p_l14781_88b0aca979_0, local_t2p_l14782_c2c348bd34_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_870_05b5363754"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_870_05b5363754, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_870_05b5363754:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_870_05b5363754 = True
    with state._heap.frame(state, (local_t2p_l14781_88b0aca979_0, local_t2p_l14782_c2c348bd34_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14781_88b0aca979_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, value_4, value_6)
            with _roots.heap.statement_context:
                value_8 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_878_0764ecd2ad = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_878_0764ecd2ad(state, local_t2p_l14783_98cb52e8b8_0, local_t2p_l14784_ad6ba0bab5_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_878_0764ecd2ad"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_878_0764ecd2ad, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_878_0764ecd2ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_878_0764ecd2ad = True
    with state._heap.frame(state, (local_t2p_l14783_98cb52e8b8_0, local_t2p_l14784_ad6ba0bab5_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14783_98cb52e8b8_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l14784_ad6ba0bab5_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_4, value_7)
            with _roots.heap.statement_context:
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_103_d1fe78cab9 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_103_d1fe78cab9(state, local_t2p_l14785_413a997ed6_0, local_t2p_l14786_9c8b6c254e_1, local_t2p_l14787_7a4826b9c8_2, local_t2p_l14788_cf7a82e2ed_3, local_t2p_l14789_77b0b817aa_4):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_103_d1fe78cab9"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_103_d1fe78cab9, unit_276a81d31fb4, unit_898a9f7f16b7, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_103_d1fe78cab9:
        from pcc_js.runtime.units.runtime_source.promise_6d7e9f3ef8.functions import part_0 as unit_276a81d31fb4
        from pcc_node_runtime.runtime.units.runtime_source import node_write_options_6dc6e0aa5d as unit_898a9f7f16b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_103_d1fe78cab9 = True
    with state._heap.frame(state, (local_t2p_l14785_413a997ed6_0, local_t2p_l14786_9c8b6c254e_1, local_t2p_l14787_7a4826b9c8_2, local_t2p_l14788_cf7a82e2ed_3, local_t2p_l14789_77b0b817aa_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_8 = unit_276a81d31fb4.fn_t2p_rt_promise_ts_jsPromiseRequireHostPr_6b2e4bc251(state)
                        with _roots.heap.statement_context:
                            value_9 = local_t2p_l14785_413a997ed6_0.get()
                            if value_9:
                                with _roots.heap.statement_context:
                                    value_10 = local_t2p_l14788_cf7a82e2ed_3.get()
                                    _roots.operands[-1].append(value_10)
                                    value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                                    _roots.operands[-1].append(value_11)
                                    value_12 = _Cell(value_11)
                                    _roots.operands[-1].append(value_12)
                                    value_13 = _Cell("signal")
                                    _roots.operands[-1].append(value_13)
                                    value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                                    _roots.operands[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _roots.operands[-1].append(value_15)
                                    value_16 = unit_898a9f7f16b7.fn_t2p_rt_node_write_options_ts_nodeWriteSi_e4e176ef68(state, value_15)
                                with _roots.heap.statement_context:
                                    value_17 = local_t2p_l14788_cf7a82e2ed_3.get()
                                    _roots.operands[-1].append(value_17)
                                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                                    _roots.operands[-1].append(value_18)
                                    value_19 = _Cell(value_18)
                                    _roots.operands[-1].append(value_19)
                                    value_20 = _Cell("encoding")
                                    _roots.operands[-1].append(value_20)
                                    value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_19, value_20)
                                    _roots.operands[-1].append(value_21)
                                with _roots.heap.statement_context:
                                    value_22 = local_t2p_l14787_7a4826b9c8_2.get()
                                    _roots.operands[-1].append(value_22)
                                    value_23 = _Cell(value_22)
                                    _roots.operands[-1].append(value_23)
                                    value_24 = fn_t2p_rt_node_fileapi_ts_writeChunk_6542___611e3ba62a(state, value_23)
                            else:
                                with _roots.heap.statement_context:
                                    value_25 = local_t2p_l14787_7a4826b9c8_2.get()
                                    _roots.operands[-1].append(value_25)
                                    value_26 = _Cell(value_25)
                                    _roots.operands[-1].append(value_26)
                                    value_27 = fn_t2p_rt_node_fileapi_ts_readBody_5654____304ae4725f(state, value_26)
                        with _roots.heap.statement_context:
                            value_28 = local_t2p_l14786_9c8b6c254e_1.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = local_t2p_l14787_7a4826b9c8_2.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = fn_t2p_rt_node_fileapi_ts_withClose_4175____3207cf7fe8(state, value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = fn_t2p_rt_node_fileapi_ts_resolve_1741____e2e58a70b7(state, value_29, value_33)
                    except _Thrown as value_7:
                        if value_7.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l14790_7cc43c6add_34 = _roots.bind(_Cell(value_7.value))
                                with _roots.heap.statement_context:
                                    value_36 = local_t2p_l14786_9c8b6c254e_1.get()
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = local_t2p_l14790_7cc43c6add_34.get()
                                    _roots.operands[-1].append(value_38)
                                    value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                                    _roots.operands[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _roots.operands[-1].append(value_40)
                                    value_41 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_37, value_40)
                        else:
                            raise
                except BaseException as value_7:
                    value_6 = value_7
                if not isinstance(value_6, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_6):
                            pass
                    except BaseException as value_7:
                        value_6 = value_7
                if value_6 is not None:
                    raise value_6
            with _roots.heap.statement_context:
                value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_42)
                raise _Return(value_42)
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_109_bbaa45f653 = False
def fn_t2p_rt_node_fileapi_ts_t2p_static_fn_109_bbaa45f653(state, local_t2p_l14791_00ceb3b84d_0, local_t2p_l14792_46e313f237_1):
    "Generated function: fn_t2p_rt_node_fileapi_ts_t2p_static_fn_109_bbaa45f653"
    global _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_109_bbaa45f653, unit_8bbb157562b1
    if not _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_109_bbaa45f653:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_rt_node_fileapi_ts_t2p_static_fn_109_bbaa45f653 = True
    with state._heap.frame(state, (local_t2p_l14791_00ceb3b84d_0, local_t2p_l14792_46e313f237_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l14791_00ceb3b84d_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l14792_46e313f237_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = fn_t2p_rt_node_fileapi_ts_reject_1844____783ce58c29(state, value_4, value_7)
            with _roots.heap.statement_context:
                value_9 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsUndefined_13096____2bf7c3a776(state)
                _roots.operands[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value
