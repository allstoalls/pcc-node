# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_commonjs_esm_ts_CommonJsNamespace_fad93d6e4f(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663633366636643664366636653661373335663635373336643566373437335f73343336663664366436663665346137333465363136643635373337303631363336353566333633323337"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7, field8, field9):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7, field8, field9]
        self._addressed = 0

    @property
    def _slot_source_41cf6794ba(self):
        return self._cell(0)

    @property
    def _slot_module_120970d812(self):
        return self._cell(1)

    @property
    def _slot_originalNames_ccc2c2d747(self):
        return self._cell(2)

    @property
    def _slot_reexports_412cfd2a26(self):
        return self._cell(3)

    @property
    def _slot_names_aeb2405681(self):
        return self._cell(4)

    @property
    def _slot_cells_57104c57fb(self):
        return self._cell(5)

    @property
    def _slot_defaultCell_c349e6c56b(self):
        return self._cell(6)

    @property
    def _slot_entries_87d05cd088(self):
        return self._cell(7)

    @property
    def _slot_preparing_d932d92a25(self):
        return self._cell(8)

    @property
    def _slot_prepared_b0f4b2e799(self):
        return self._cell(9)

_linked_fn_t2p_rt_commonjs_esm_ts_sourceNamespace_9_d87c2a4a49 = False
def fn_t2p_rt_commonjs_esm_ts_sourceNamespace_9_d87c2a4a49(state, local_t2p_l14139_fbd6726b06_0):
    "Generated function: fn_t2p_rt_commonjs_esm_ts_sourceNamespace_9_d87c2a4a49"
    global _linked_fn_t2p_rt_commonjs_esm_ts_sourceNamespace_9_d87c2a4a49, unit_73e301235121
    if not _linked_fn_t2p_rt_commonjs_esm_ts_sourceNamespace_9_d87c2a4a49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_commonjs_esm_ts_sourceNamespace_9_d87c2a4a49 = True
    with state._heap.frame(state, (local_t2p_l14139_fbd6726b06_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14140_d5c0a96192_1 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_3 = local_t2p_l14140_d5c0a96192_1
                            value_4 = state.global_t2p_rt_commonjs_esm_ts_namespaces_880____985fe0e64c.get()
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
                                value_11 = state.global_t2p_rt_commonjs_esm_ts_namespaces_880____985fe0e64c.get()
                                _roots.operands[-1].append(value_11)
                                if value_11 is None:
                                    raise PortableFault(1, None)
                                value_12 = value_11.get()
                                _roots.operands[-1].append(value_12)
                                value_13 = local_t2p_l14140_d5c0a96192_1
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
                                value_19 = local_t2p_l14139_fbd6726b06_0.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = _reference_identity(value_18) == _reference_identity(value_19)
                                if value_20:
                                    try:
                                        value_21 = state.global_t2p_rt_commonjs_esm_ts_namespaces_880____985fe0e64c.get()
                                        if value_21 is None:
                                            raise PortableFault(1, None)
                                        value_22 = value_21.get()
                                        value_23 = local_t2p_l14140_d5c0a96192_1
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
                                value_27 = local_t2p_l14140_d5c0a96192_1
                                value_28 = value_27 + 1.0
                                local_t2p_l14140_d5c0a96192_1 = value_28
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_29 = _Cell("t2p: CommonJS reexport metadata is not instantiated")
                _roots.operands[-1].append(value_29)
                value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_29)
                _roots.operands[-1].append(value_30)
            try:
                value_31 = state.global_t2p_rt_commonjs_esm_ts_namespaces_880____985fe0e64c.get()
                if value_31 is None:
                    raise PortableFault(1, None)
                value_32 = value_31.get()
                value_33 = 0.0
                if math.isnan(value_33):
                    value_33 = 0
                elif math.isinf(value_33):
                    value_33 = ((1 << 64) - 1) if value_33 > 0 else 0
                else:
                    value_33 = int(value_33)
                value_34 = int(value_33) & ((1 << 64) - 1)
                if value_34 < 0 or value_34 >= len(value_32.cells):
                    raise PortableFault(1, None)
                value_35 = value_32.cells[value_34].get()
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_esm_ts_addName_1172____0c6342146e(state, local_t2p_l14141_23cea77dfb_0, local_t2p_l14142_57d1df0157_1) -> None:
    "Generated function: fn_t2p_rt_commonjs_esm_ts_addName_1172____0c6342146e"
    with state._heap.frame(state, (local_t2p_l14141_23cea77dfb_0, local_t2p_l14142_57d1df0157_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14143_203d8c2a10_2 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_4 = local_t2p_l14143_203d8c2a10_2
                            value_5 = local_t2p_l14141_23cea77dfb_0.get()
                            if value_5 is None:
                                raise PortableFault(1, None)
                            value_6 = value_5.get()
                            value_7 = len(value_6.cells)
                            value_8 = int(value_7) & ((1 << 64) - 1)
                            value_9 = float(value_8)
                            value_10 = value_4 < value_9
                            value_11 = value_10
                        finally:
                            _roots.heap.poll()
                        if not value_11:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_12 = local_t2p_l14141_23cea77dfb_0.get()
                                _roots.operands[-1].append(value_12)
                                if value_12 is None:
                                    raise PortableFault(1, None)
                                value_13 = value_12.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = local_t2p_l14143_203d8c2a10_2
                                value_15 = _roots.keep(value_14)
                                if math.isnan(value_15):
                                    value_15 = 0
                                elif math.isinf(value_15):
                                    value_15 = ((1 << 64) - 1) if value_15 > 0 else 0
                                else:
                                    value_15 = int(value_15)
                                value_16 = int(value_15) & ((1 << 64) - 1)
                                if value_16 < 0 or value_16 >= len(value_13.cells):
                                    raise PortableFault(1, None)
                                value_17 = value_13.cells[value_16].get()
                                value_18 = local_t2p_l14142_57d1df0157_1.get()
                                value_19 = value_17 == value_18
                                if value_19:
                                    try:
                                        return None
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
                                value_20 = local_t2p_l14143_203d8c2a10_2
                                value_21 = value_20 + 1.0
                                local_t2p_l14143_203d8c2a10_2 = value_21
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_22 = local_t2p_l14141_23cea77dfb_0.get()
                _roots.operands[-1].append(value_22)
                if value_22 is None:
                    raise PortableFault(1, None)
                value_23 = value_22.get()
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l14142_57d1df0157_1.get()
                value_25 = _roots.keep(value_23.capacity)
                try:
                    value_23.cells.append(_Cell(value_24))
                    value_26 = _roots.keep(len(value_23.cells))
                    value_23.capacity = value_25 if value_26 <= value_25 else max(value_26, max(1, value_25 * 2))
                    if value_23.capacity != value_25:
                        value_23.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_esm_ts_cellExport_1301___c00916487d = False
def fn_t2p_rt_commonjs_esm_ts_cellExport_1301___c00916487d(state, local_t2p_l14144_df1468ea37_0, local_t2p_l14145_efbe487847_1, local_t2p_l14146_2dace994a7_2):
    "Generated function: fn_t2p_rt_commonjs_esm_ts_cellExport_1301___c00916487d"
    global _linked_fn_t2p_rt_commonjs_esm_ts_cellExport_1301___c00916487d, unit_5f1acd6a945c
    if not _linked_fn_t2p_rt_commonjs_esm_ts_cellExport_1301___c00916487d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_rt_commonjs_esm_ts_cellExport_1301___c00916487d = True
    with state._heap.frame(state, (local_t2p_l14144_df1468ea37_0, local_t2p_l14145_efbe487847_1, local_t2p_l14146_2dace994a7_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l14145_efbe487847_1.get()
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l14144_df1468ea37_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l14145_efbe487847_1.get()
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l14146_2dace994a7_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12(capture0):
                    def invoke():
                        return fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_141_61525f5ec6(state, capture0)
                    def clone():
                        value_13 = capture0.get()
                        value_14 = _Cell(value_13)
                        return value_12(value_14)
                    return _Function(fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_141_61525f5ec6, invoke, clone, state._function_code(fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_141_61525f5ec6), (state, capture0,))
                value_15 = _roots.keep(value_12(value_11))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_6a3577135a(state, value_5, value_7, value_9, value_16)
                _roots.operands[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_esm_ts_syntheticCell_145_0b71d55342 = False
def fn_t2p_rt_commonjs_esm_ts_syntheticCell_145_0b71d55342(state, local_t2p_l14147_bc1ef47927_0):
    "Generated function: fn_t2p_rt_commonjs_esm_ts_syntheticCell_145_0b71d55342"
    global _linked_fn_t2p_rt_commonjs_esm_ts_syntheticCell_145_0b71d55342, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_rt_commonjs_esm_ts_syntheticCell_145_0b71d55342:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_commonjs_esm_ts_syntheticCell_145_0b71d55342 = True
    with state._heap.frame(state, (local_t2p_l14147_bc1ef47927_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14147_bc1ef47927_0.get()
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(True)
                _roots.operands[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_3, value_4)
                _roots.operands[-1].append(value_5)
                local_t2p_l14148_c0b9f60c96_5 = _roots.bind(_Cell(value_5))
            with _roots.heap.statement_context:
                value_7 = local_t2p_l14148_c0b9f60c96_5.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_8, value_10)
            try:
                value_12 = local_t2p_l14148_c0b9f60c96_5.get()
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_esm_ts_prepare_1596____e178729bed = False
def fn_t2p_rt_commonjs_esm_ts_prepare_1596____e178729bed(state, local_t2p_l14149_3eb706fcc4_0) -> None:
    "Generated function: fn_t2p_rt_commonjs_esm_ts_prepare_1596____e178729bed"
    global _linked_fn_t2p_rt_commonjs_esm_ts_prepare_1596____e178729bed, unit_73e301235121
    if not _linked_fn_t2p_rt_commonjs_esm_ts_prepare_1596____e178729bed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_rt_commonjs_esm_ts_prepare_1596____e178729bed = True
    with state._heap.frame(state, (local_t2p_l14149_3eb706fcc4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14149_3eb706fcc4_0.get()
                _roots.operands[-1].append(value_2)
                if value_2 is None:
                    raise PortableFault(1, None)
                value_3 = value_2.get()
                _roots.operands[-1].append(value_3)
                value_4 = (value_3._fields[9].get() if value_3._addressed & (1 << 9) else value_3._fields[9])
                if value_4:
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14149_3eb706fcc4_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[8].get() if value_6._addressed & (1 << 8) else value_6._fields[8])
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = _Cell("t2p: cyclic CommonJS reexport preparation is not admitted")
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsFault_88071____d388254f5f(state, value_8)
                        _roots.operands[-1].append(value_9)
                    try:
                        return None
                    finally:
                        _roots.heap.poll()
                else:
                    pass
            try:
                value_10 = None
                try:
                    value_12 = local_t2p_l14149_3eb706fcc4_0.get()
                    if value_12 is None:
                        raise PortableFault(1, None)
                    value_13 = value_12.get()
                    value_11 = value_13
                except PortableFault as value_14:
                    value_10 = value_14
                    value_11 = None
                if value_10 is not None:
                    raise value_10
                value_11._cell(8).value = True
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14150_3a20eec245_14 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_16 = local_t2p_l14150_3a20eec245_14
                            value_17 = local_t2p_l14149_3eb706fcc4_0.get()
                            if value_17 is None:
                                raise PortableFault(1, None)
                            value_18 = value_17.get()
                            value_19 = (value_18._fields[2].get() if value_18._addressed & (1 << 2) else value_18._fields[2])
                            if value_19 is None:
                                raise PortableFault(1, None)
                            value_20 = value_19.get()
                            value_21 = len(value_20.cells)
                            value_22 = int(value_21) & ((1 << 64) - 1)
                            value_23 = float(value_22)
                            value_24 = value_16 < value_23
                            value_25 = value_24
                        finally:
                            _roots.heap.poll()
                        if not value_25:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_26 = local_t2p_l14149_3eb706fcc4_0.get()
                                _roots.operands[-1].append(value_26)
                                if value_26 is None:
                                    raise PortableFault(1, None)
                                value_27 = value_26.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = (value_27._fields[4].get() if value_27._addressed & (1 << 4) else value_27._fields[4])
                                _roots.operands[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = local_t2p_l14149_3eb706fcc4_0.get()
                                _roots.operands[-1].append(value_30)
                                if value_30 is None:
                                    raise PortableFault(1, None)
                                value_31 = value_30.get()
                                _roots.operands[-1].append(value_31)
                                value_32 = (value_31._fields[2].get() if value_31._addressed & (1 << 2) else value_31._fields[2])
                                _roots.operands[-1].append(value_32)
                                if value_32 is None:
                                    raise PortableFault(1, None)
                                value_33 = value_32.get()
                                _roots.operands[-1].append(value_33)
                                value_34 = local_t2p_l14150_3a20eec245_14
                                value_35 = _roots.keep(value_34)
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
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = fn_t2p_rt_commonjs_esm_ts_addName_1172____0c6342146e(state, value_29, value_38)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_40 = local_t2p_l14150_3a20eec245_14
                                value_41 = value_40 + 1.0
                                local_t2p_l14150_3a20eec245_14 = value_41
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_42 = local_t2p_l14149_3eb706fcc4_0.get()
                _roots.operands[-1].append(value_42)
                if value_42 is None:
                    raise PortableFault(1, None)
                value_43 = value_42.get()
                _roots.operands[-1].append(value_43)
                value_44 = (value_43._fields[3].get() if value_43._addressed & (1 << 3) else value_43._fields[3])
                _roots.operands[-1].append(value_44)
                if value_44 is None:
                    raise PortableFault(1, None)
                value_45 = value_44.invoke()
                _roots.operands[-1].append(value_45)
                local_t2p_l14151_c4b4ec005b_45 = _roots.bind(_Cell(value_45))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14152_99f3783729_46 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_48 = local_t2p_l14152_99f3783729_46
                            value_49 = local_t2p_l14151_c4b4ec005b_45.get()
                            if value_49 is None:
                                raise PortableFault(1, None)
                            value_50 = value_49.get()
                            value_51 = len(value_50.cells)
                            value_52 = int(value_51) & ((1 << 64) - 1)
                            value_53 = float(value_52)
                            value_54 = value_48 < value_53
                            value_55 = value_54
                        finally:
                            _roots.heap.poll()
                        if not value_55:
                            break
                        try:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_56 = local_t2p_l14151_c4b4ec005b_45.get()
                                    _roots.operands[-1].append(value_56)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _roots.operands[-1].append(value_57)
                                    value_58 = local_t2p_l14152_99f3783729_46
                                    value_59 = _roots.keep(value_58)
                                    if math.isnan(value_59):
                                        value_59 = 0
                                    elif math.isinf(value_59):
                                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                    else:
                                        value_59 = int(value_59)
                                    value_60 = int(value_59) & ((1 << 64) - 1)
                                    if value_60 < 0 or value_60 >= len(value_57.cells):
                                        raise PortableFault(1, None)
                                    value_61 = value_57.cells[value_60].get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = fn_t2p_rt_commonjs_esm_ts_sourceNamespace_9_d87c2a4a49(state, value_62)
                                    _roots.operands[-1].append(value_63)
                                    local_t2p_l14153_4d8da36cb7_63 = _roots.bind(_Cell(value_63))
                                with _roots.heap.statement_context:
                                    value_65 = local_t2p_l14153_4d8da36cb7_63.get()
                                    _roots.operands[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _roots.operands[-1].append(value_66)
                                    value_67 = fn_t2p_rt_commonjs_esm_ts_prepare_1596____e178729bed(state, value_66)
                                with _roots.heap.statement_context:
                                    try:
                                        local_t2p_l14154_dfe6e15202_67 = 0.0
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_69 = local_t2p_l14154_dfe6e15202_67
                                                value_70 = local_t2p_l14153_4d8da36cb7_63.get()
                                                if value_70 is None:
                                                    raise PortableFault(1, None)
                                                value_71 = value_70.get()
                                                value_72 = (value_71._fields[4].get() if value_71._addressed & (1 << 4) else value_71._fields[4])
                                                if value_72 is None:
                                                    raise PortableFault(1, None)
                                                value_73 = value_72.get()
                                                value_74 = len(value_73.cells)
                                                value_75 = int(value_74) & ((1 << 64) - 1)
                                                value_76 = float(value_75)
                                                value_77 = value_69 < value_76
                                                value_78 = value_77
                                            finally:
                                                _roots.heap.poll()
                                            if not value_78:
                                                break
                                            try:
                                                def value_79():
                                                    nonlocal local_t2p_l14152_99f3783729_46, local_t2p_l14154_dfe6e15202_67
                                                    with _roots.heap.statement_context:
                                                        value_80 = local_t2p_l14149_3eb706fcc4_0.get()
                                                        _roots.operands[-1].append(value_80)
                                                        if value_80 is None:
                                                            raise PortableFault(1, None)
                                                        value_81 = value_80.get()
                                                        _roots.operands[-1].append(value_81)
                                                        value_82 = (value_81._fields[4].get() if value_81._addressed & (1 << 4) else value_81._fields[4])
                                                        _roots.operands[-1].append(value_82)
                                                        value_83 = _Cell(value_82)
                                                        _roots.operands[-1].append(value_83)
                                                        value_84 = local_t2p_l14153_4d8da36cb7_63.get()
                                                        _roots.operands[-1].append(value_84)
                                                        if value_84 is None:
                                                            raise PortableFault(1, None)
                                                        value_85 = value_84.get()
                                                        _roots.operands[-1].append(value_85)
                                                        value_86 = (value_85._fields[4].get() if value_85._addressed & (1 << 4) else value_85._fields[4])
                                                        _roots.operands[-1].append(value_86)
                                                        if value_86 is None:
                                                            raise PortableFault(1, None)
                                                        value_87 = value_86.get()
                                                        _roots.operands[-1].append(value_87)
                                                        value_88 = local_t2p_l14154_dfe6e15202_67
                                                        value_89 = _roots.keep(value_88)
                                                        if math.isnan(value_89):
                                                            value_89 = 0
                                                        elif math.isinf(value_89):
                                                            value_89 = ((1 << 64) - 1) if value_89 > 0 else 0
                                                        else:
                                                            value_89 = int(value_89)
                                                        value_90 = int(value_89) & ((1 << 64) - 1)
                                                        if value_90 < 0 or value_90 >= len(value_87.cells):
                                                            raise PortableFault(1, None)
                                                        value_91 = value_87.cells[value_90].get()
                                                        value_92 = _Cell(value_91)
                                                        _roots.operands[-1].append(value_92)
                                                        value_93 = fn_t2p_rt_commonjs_esm_ts_addName_1172____0c6342146e(state, value_83, value_92)
                                                value_79()
                                            except _Continue:
                                                pass
                                            except _Break:
                                                break
                                            try:
                                                def value_94():
                                                    nonlocal local_t2p_l14152_99f3783729_46, local_t2p_l14154_dfe6e15202_67
                                                    try:
                                                        value_95 = local_t2p_l14154_dfe6e15202_67
                                                        value_96 = value_95 + 1.0
                                                        local_t2p_l14154_dfe6e15202_67 = value_96
                                                    finally:
                                                        _roots.heap.poll()
                                                value_94()
                                            except _Continue:
                                                continue
                                            except _Break:
                                                break
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_97 = local_t2p_l14152_99f3783729_46
                                value_98 = value_97 + 1.0
                                local_t2p_l14152_99f3783729_46 = value_98
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_99 = local_t2p_l14149_3eb706fcc4_0.get()
                _roots.operands[-1].append(value_99)
                if value_99 is None:
                    raise PortableFault(1, None)
                value_100 = value_99.get()
                _roots.operands[-1].append(value_100)
                value_101 = (value_100._fields[7].get() if value_100._addressed & (1 << 7) else value_100._fields[7])
                _roots.operands[-1].append(value_101)
                if value_101 is None:
                    raise PortableFault(1, None)
                value_102 = value_101.get()
                _roots.operands[-1].append(value_102)
                value_103 = local_t2p_l14149_3eb706fcc4_0.get()
                _roots.operands[-1].append(value_103)
                if value_103 is None:
                    raise PortableFault(1, None)
                value_104 = value_103.get()
                _roots.operands[-1].append(value_104)
                value_105 = (value_104._fields[1].get() if value_104._addressed & (1 << 1) else value_104._fields[1])
                _roots.operands[-1].append(value_105)
                value_106 = _Cell(value_105)
                _roots.operands[-1].append(value_106)
                value_107 = _Cell("default")
                _roots.operands[-1].append(value_107)
                value_108 = local_t2p_l14149_3eb706fcc4_0.get()
                _roots.operands[-1].append(value_108)
                if value_108 is None:
                    raise PortableFault(1, None)
                value_109 = value_108.get()
                _roots.operands[-1].append(value_109)
                value_110 = (value_109._fields[6].get() if value_109._addressed & (1 << 6) else value_109._fields[6])
                _roots.operands[-1].append(value_110)
                value_111 = _Cell(value_110)
                _roots.operands[-1].append(value_111)
                value_112 = fn_t2p_rt_commonjs_esm_ts_cellExport_1301___c00916487d(state, value_106, value_107, value_111)
                _roots.operands[-1].append(value_112)
                value_113 = _roots.keep(value_102.capacity)
                try:
                    value_102.cells.append(_Cell(value_112))
                    value_114 = _roots.keep(len(value_102.cells))
                    value_102.capacity = value_113 if value_114 <= value_113 else max(value_114, max(1, value_113 * 2))
                    if value_102.capacity != value_113:
                        value_102.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14155_1161312b1e_114 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_116 = local_t2p_l14155_1161312b1e_114
                            value_117 = local_t2p_l14149_3eb706fcc4_0.get()
                            if value_117 is None:
                                raise PortableFault(1, None)
                            value_118 = value_117.get()
                            value_119 = (value_118._fields[4].get() if value_118._addressed & (1 << 4) else value_118._fields[4])
                            if value_119 is None:
                                raise PortableFault(1, None)
                            value_120 = value_119.get()
                            value_121 = len(value_120.cells)
                            value_122 = int(value_121) & ((1 << 64) - 1)
                            value_123 = float(value_122)
                            value_124 = value_116 < value_123
                            value_125 = value_124
                        finally:
                            _roots.heap.poll()
                        if not value_125:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_126 = local_t2p_l14149_3eb706fcc4_0.get()
                                    if value_126 is None:
                                        raise PortableFault(1, None)
                                    value_127 = value_126.get()
                                    value_128 = (value_127._fields[4].get() if value_127._addressed & (1 << 4) else value_127._fields[4])
                                    if value_128 is None:
                                        raise PortableFault(1, None)
                                    value_129 = value_128.get()
                                    value_130 = local_t2p_l14155_1161312b1e_114
                                    value_131 = value_130
                                    if math.isnan(value_131):
                                        value_131 = 0
                                    elif math.isinf(value_131):
                                        value_131 = ((1 << 64) - 1) if value_131 > 0 else 0
                                    else:
                                        value_131 = int(value_131)
                                    value_132 = int(value_131) & ((1 << 64) - 1)
                                    if value_132 < 0 or value_132 >= len(value_129.cells):
                                        raise PortableFault(1, None)
                                    value_133 = value_129.cells[value_132].get()
                                    local_t2p_l14156_25eee7d844_133 = value_133
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_135 = local_t2p_l14156_25eee7d844_133
                                    value_136 = _Cell(value_135)
                                    _roots.operands[-1].append(value_136)
                                    value_137 = fn_t2p_rt_commonjs_esm_ts_syntheticCell_145_0b71d55342(state, value_136)
                                    _roots.operands[-1].append(value_137)
                                    local_t2p_l14157_7ee7d08af7_137 = _roots.bind(_Cell(value_137))
                                with _roots.heap.statement_context:
                                    value_139 = local_t2p_l14149_3eb706fcc4_0.get()
                                    _roots.operands[-1].append(value_139)
                                    if value_139 is None:
                                        raise PortableFault(1, None)
                                    value_140 = value_139.get()
                                    _roots.operands[-1].append(value_140)
                                    value_141 = (value_140._fields[5].get() if value_140._addressed & (1 << 5) else value_140._fields[5])
                                    _roots.operands[-1].append(value_141)
                                    if value_141 is None:
                                        raise PortableFault(1, None)
                                    value_142 = value_141.get()
                                    _roots.operands[-1].append(value_142)
                                    value_143 = local_t2p_l14157_7ee7d08af7_137.get()
                                    _roots.operands[-1].append(value_143)
                                    value_144 = _roots.keep(value_142.capacity)
                                    try:
                                        value_142.cells.append(_Cell(value_143))
                                        value_145 = _roots.keep(len(value_142.cells))
                                        value_142.capacity = value_144 if value_145 <= value_144 else max(value_145, max(1, value_144 * 2))
                                        if value_142.capacity != value_144:
                                            value_142.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                with _roots.heap.statement_context:
                                    value_146 = local_t2p_l14156_25eee7d844_133
                                    value_147 = value_146 != "default"
                                    if value_147:
                                        def value_148():
                                            nonlocal local_t2p_l14155_1161312b1e_114, local_t2p_l14156_25eee7d844_133
                                            with _roots.heap.statement_context:
                                                value_149 = local_t2p_l14149_3eb706fcc4_0.get()
                                                _roots.operands[-1].append(value_149)
                                                if value_149 is None:
                                                    raise PortableFault(1, None)
                                                value_150 = value_149.get()
                                                _roots.operands[-1].append(value_150)
                                                value_151 = (value_150._fields[7].get() if value_150._addressed & (1 << 7) else value_150._fields[7])
                                                _roots.operands[-1].append(value_151)
                                                if value_151 is None:
                                                    raise PortableFault(1, None)
                                                value_152 = value_151.get()
                                                _roots.operands[-1].append(value_152)
                                                value_153 = local_t2p_l14149_3eb706fcc4_0.get()
                                                _roots.operands[-1].append(value_153)
                                                if value_153 is None:
                                                    raise PortableFault(1, None)
                                                value_154 = value_153.get()
                                                _roots.operands[-1].append(value_154)
                                                value_155 = (value_154._fields[1].get() if value_154._addressed & (1 << 1) else value_154._fields[1])
                                                _roots.operands[-1].append(value_155)
                                                value_156 = _Cell(value_155)
                                                _roots.operands[-1].append(value_156)
                                                value_157 = local_t2p_l14156_25eee7d844_133
                                                value_158 = _Cell(value_157)
                                                _roots.operands[-1].append(value_158)
                                                value_159 = local_t2p_l14157_7ee7d08af7_137.get()
                                                _roots.operands[-1].append(value_159)
                                                value_160 = _Cell(value_159)
                                                _roots.operands[-1].append(value_160)
                                                value_161 = fn_t2p_rt_commonjs_esm_ts_cellExport_1301___c00916487d(state, value_156, value_158, value_160)
                                                _roots.operands[-1].append(value_161)
                                                value_162 = _roots.keep(value_152.capacity)
                                                try:
                                                    value_152.cells.append(_Cell(value_161))
                                                    value_163 = _roots.keep(len(value_152.cells))
                                                    value_152.capacity = value_162 if value_163 <= value_162 else max(value_163, max(1, value_162 * 2))
                                                    if value_152.capacity != value_162:
                                                        value_152.owner = object()
                                                except (MemoryError, OverflowError):
                                                    raise PortableFault(1, None)
                                        value_148()
                                    else:
                                        pass
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_164 = local_t2p_l14155_1161312b1e_114
                                value_165 = value_164 + 1.0
                                local_t2p_l14155_1161312b1e_114 = value_165
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            try:
                value_166 = None
                try:
                    value_168 = local_t2p_l14149_3eb706fcc4_0.get()
                    if value_168 is None:
                        raise PortableFault(1, None)
                    value_169 = value_168.get()
                    value_167 = value_169
                except PortableFault as value_170:
                    value_166 = value_170
                    value_167 = None
                if value_166 is not None:
                    raise value_166
                value_167._cell(8).value = False
            finally:
                _roots.heap.poll()
            try:
                value_171 = None
                try:
                    value_173 = local_t2p_l14149_3eb706fcc4_0.get()
                    if value_173 is None:
                        raise PortableFault(1, None)
                    value_174 = value_173.get()
                    value_172 = value_174
                except PortableFault as value_175:
                    value_171 = value_175
                    value_172 = None
                if value_171 is not None:
                    raise value_171
                value_172._cell(9).value = True
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_esm_ts_evaluate_2415____d196257438 = False
def fn_t2p_rt_commonjs_esm_ts_evaluate_2415____d196257438(state, local_t2p_l14158_132d9e831c_0) -> None:
    "Generated function: fn_t2p_rt_commonjs_esm_ts_evaluate_2415____d196257438"
    global _linked_fn_t2p_rt_commonjs_esm_ts_evaluate_2415____d196257438, unit_8bbb157562b1, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_fd4c3d38e002
    if not _linked_fn_t2p_rt_commonjs_esm_ts_evaluate_2415____d196257438:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn_t2p_rt_commonjs_esm_ts_evaluate_2415____d196257438 = True
    with state._heap.frame(state, (local_t2p_l14158_132d9e831c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14158_132d9e831c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_commonjs_esm_ts_prepare_1596____e178729bed(state, value_3)
            with _roots.heap.statement_context:
                value_5 = local_t2p_l14158_132d9e831c_0.get()
                _roots.operands[-1].append(value_5)
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                _roots.operands[-1].append(value_6)
                value_7 = (value_6._fields[0].get() if value_6._addressed & (1 << 0) else value_6._fields[0])
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsLoadForImpo_a0316bae5d(state, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l14159_d05ad78c98_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14160_fba4540297_10 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_12 = local_t2p_l14160_fba4540297_10
                            value_13 = local_t2p_l14158_132d9e831c_0.get()
                            if value_13 is None:
                                raise PortableFault(1, None)
                            value_14 = value_13.get()
                            value_15 = (value_14._fields[4].get() if value_14._addressed & (1 << 4) else value_14._fields[4])
                            if value_15 is None:
                                raise PortableFault(1, None)
                            value_16 = value_15.get()
                            value_17 = len(value_16.cells)
                            value_18 = int(value_17) & ((1 << 64) - 1)
                            value_19 = float(value_18)
                            value_20 = value_12 < value_19
                            value_21 = value_20
                        finally:
                            _roots.heap.poll()
                        if not value_21:
                            break
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_22 = local_t2p_l14158_132d9e831c_0.get()
                                    if value_22 is None:
                                        raise PortableFault(1, None)
                                    value_23 = value_22.get()
                                    value_24 = (value_23._fields[4].get() if value_23._addressed & (1 << 4) else value_23._fields[4])
                                    if value_24 is None:
                                        raise PortableFault(1, None)
                                    value_25 = value_24.get()
                                    value_26 = local_t2p_l14160_fba4540297_10
                                    value_27 = value_26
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
                                    local_t2p_l14161_afed57dc11_29 = value_29
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_31 = local_t2p_l14159_d05ad78c98_9.get()
                                    _roots.operands[-1].append(value_31)
                                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                                    _roots.operands[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _roots.operands[-1].append(value_33)
                                    value_34 = local_t2p_l14161_afed57dc11_29
                                    value_35 = _Cell(value_34)
                                    _roots.operands[-1].append(value_35)
                                    value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsHasOwnProperty_231606___d4b5a72896(state, value_33, value_35)
                                    value_37 = _roots.keep(not (value_36))
                                    value_38 = value_37
                                    if not value_37:
                                        value_39 = local_t2p_l14161_afed57dc11_29
                                        value_40 = value_39 == "default"
                                        value_38 = value_40
                                    if value_38:
                                        def value_41():
                                            nonlocal local_t2p_l14160_fba4540297_10, local_t2p_l14161_afed57dc11_29
                                            with _roots.heap.statement_context:
                                                raise _Continue()
                                        value_41()
                                    else:
                                        pass
                                try:
                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                    local_t2p_l14162_710216e50e_42 = _roots.bind(_Cell(value_42))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.statement_context:
                                    value_44 = _roots.keep(None)
                                    try:
                                        try:
                                            def value_46():
                                                nonlocal local_t2p_l14160_fba4540297_10, local_t2p_l14161_afed57dc11_29
                                                with _roots.heap.statement_context:
                                                    value_47 = local_t2p_l14159_d05ad78c98_9.get()
                                                    _roots.operands[-1].append(value_47)
                                                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                                    _roots.operands[-1].append(value_48)
                                                    value_49 = _Cell(value_48)
                                                    _roots.operands[-1].append(value_49)
                                                    value_50 = local_t2p_l14161_afed57dc11_29
                                                    value_51 = _Cell(value_50)
                                                    _roots.operands[-1].append(value_51)
                                                    value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_49, value_51)
                                                    _roots.operands[-1].append(value_52)
                                                    local_t2p_l14162_710216e50e_42.value = _storage._store_37f69ecb266d05(local_t2p_l14162_710216e50e_42.value, value_52)
                                            value_46()
                                        except _Thrown as value_45:
                                            if value_45.type_key == "_exception_37f69ecb266d05":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l14163_1523f6e217_52 = _roots.bind(_Cell(value_45.value))
                                            else:
                                                raise
                                    except BaseException as value_45:
                                        value_44 = value_45
                                    if not isinstance(value_44, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_44):
                                                pass
                                        except BaseException as value_45:
                                            value_44 = value_45
                                    if value_44 is not None:
                                        raise value_44
                                with _roots.heap.statement_context:
                                    value_54 = local_t2p_l14158_132d9e831c_0.get()
                                    _roots.operands[-1].append(value_54)
                                    if value_54 is None:
                                        raise PortableFault(1, None)
                                    value_55 = value_54.get()
                                    _roots.operands[-1].append(value_55)
                                    value_56 = (value_55._fields[5].get() if value_55._addressed & (1 << 5) else value_55._fields[5])
                                    _roots.operands[-1].append(value_56)
                                    if value_56 is None:
                                        raise PortableFault(1, None)
                                    value_57 = value_56.get()
                                    _roots.operands[-1].append(value_57)
                                    value_58 = local_t2p_l14160_fba4540297_10
                                    value_59 = _roots.keep(value_58)
                                    if math.isnan(value_59):
                                        value_59 = 0
                                    elif math.isinf(value_59):
                                        value_59 = ((1 << 64) - 1) if value_59 > 0 else 0
                                    else:
                                        value_59 = int(value_59)
                                    value_60 = int(value_59) & ((1 << 64) - 1)
                                    if value_60 < 0 or value_60 >= len(value_57.cells):
                                        raise PortableFault(1, None)
                                    value_61 = value_57.cells[value_60].get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = local_t2p_l14162_710216e50e_42.get()
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleWrite_5780____e189378951(state, value_62, value_65)
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            try:
                                value_67 = local_t2p_l14160_fba4540297_10
                                value_68 = value_67 + 1.0
                                local_t2p_l14160_fba4540297_10 = value_68
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                value_69 = local_t2p_l14158_132d9e831c_0.get()
                _roots.operands[-1].append(value_69)
                if value_69 is None:
                    raise PortableFault(1, None)
                value_70 = value_69.get()
                _roots.operands[-1].append(value_70)
                value_71 = (value_70._fields[6].get() if value_70._addressed & (1 << 6) else value_70._fields[6])
                _roots.operands[-1].append(value_71)
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = local_t2p_l14159_d05ad78c98_9.get()
                _roots.operands[-1].append(value_73)
                value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                _roots.operands[-1].append(value_74)
                value_75 = _Cell(value_74)
                _roots.operands[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleWrite_5780____e189378951(state, value_72, value_75)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_commonjs_esm_ts_jsCommonJsEsm_292_c5dd21eceb = False
def fn_t2p_rt_commonjs_esm_ts_jsCommonJsEsm_292_c5dd21eceb(state, local_t2p_l14164_8a1271de37_0, local_t2p_l14165_1bad952889_1, local_t2p_l14166_3eb0924be4_2):
    "Generated function: fn_t2p_rt_commonjs_esm_ts_jsCommonJsEsm_292_c5dd21eceb"
    global _linked_fn_t2p_rt_commonjs_esm_ts_jsCommonJsEsm_292_c5dd21eceb, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_rt_commonjs_esm_ts_jsCommonJsEsm_292_c5dd21eceb:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_rt_commonjs_esm_ts_jsCommonJsEsm_292_c5dd21eceb = True
    with state._heap.frame(state, (local_t2p_l14164_8a1271de37_0, local_t2p_l14165_1bad952889_1, local_t2p_l14166_3eb0924be4_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                try:
                    local_t2p_l14167_e125142ae3_3 = 0.0
                finally:
                    _roots.heap.poll()
                with _roots.heap.statement_context:
                    while True:
                        try:
                            value_5 = local_t2p_l14167_e125142ae3_3
                            value_6 = state.global_t2p_rt_commonjs_esm_ts_namespaces_880____985fe0e64c.get()
                            if value_6 is None:
                                raise PortableFault(1, None)
                            value_7 = value_6.get()
                            value_8 = len(value_7.cells)
                            value_9 = int(value_8) & ((1 << 64) - 1)
                            value_10 = float(value_9)
                            value_11 = value_5 < value_10
                            value_12 = value_11
                        finally:
                            _roots.heap.poll()
                        if not value_12:
                            break
                        try:
                            with _roots.heap.statement_context:
                                value_13 = state.global_t2p_rt_commonjs_esm_ts_namespaces_880____985fe0e64c.get()
                                _roots.operands[-1].append(value_13)
                                if value_13 is None:
                                    raise PortableFault(1, None)
                                value_14 = value_13.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = local_t2p_l14167_e125142ae3_3
                                value_16 = _roots.keep(value_15)
                                if math.isnan(value_16):
                                    value_16 = 0
                                elif math.isinf(value_16):
                                    value_16 = ((1 << 64) - 1) if value_16 > 0 else 0
                                else:
                                    value_16 = int(value_16)
                                value_17 = int(value_16) & ((1 << 64) - 1)
                                if value_17 < 0 or value_17 >= len(value_14.cells):
                                    raise PortableFault(1, None)
                                value_18 = value_14.cells[value_17].get()
                                _roots.operands[-1].append(value_18)
                                if value_18 is None:
                                    raise PortableFault(1, None)
                                value_19 = value_18.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = (value_19._fields[0].get() if value_19._addressed & (1 << 0) else value_19._fields[0])
                                _roots.operands[-1].append(value_20)
                                value_21 = local_t2p_l14164_8a1271de37_0.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = _reference_identity(value_20) == _reference_identity(value_21)
                                if value_22:
                                    try:
                                        value_23 = state.global_t2p_rt_commonjs_esm_ts_namespaces_880____985fe0e64c.get()
                                        if value_23 is None:
                                            raise PortableFault(1, None)
                                        value_24 = value_23.get()
                                        value_25 = local_t2p_l14167_e125142ae3_3
                                        value_26 = value_25
                                        if math.isnan(value_26):
                                            value_26 = 0
                                        elif math.isinf(value_26):
                                            value_26 = ((1 << 64) - 1) if value_26 > 0 else 0
                                        else:
                                            value_26 = int(value_26)
                                        value_27 = int(value_26) & ((1 << 64) - 1)
                                        if value_27 < 0 or value_27 >= len(value_24.cells):
                                            raise PortableFault(1, None)
                                        value_28 = value_24.cells[value_27].get()
                                        if value_28 is None:
                                            raise PortableFault(1, None)
                                        value_29 = value_28.get()
                                        value_30 = (value_29._fields[1].get() if value_29._addressed & (1 << 1) else value_29._fields[1])
                                        _roots.operands[0].append(value_30)
                                        return value_30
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
                                value_31 = local_t2p_l14167_e125142ae3_3
                                value_32 = value_31 + 1.0
                                local_t2p_l14167_e125142ae3_3 = value_32
                            finally:
                                _roots.heap.poll()
                        except _Continue:
                            continue
                        except _Break:
                            break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_33 = _Vector([], 0)
                        local_t2p_l14168_48c718c48e_33 = _roots.bind(_Cell(value_33))
                    finally:
                        _roots.heap.poll()
                    value_35 = _roots.keep(local_t2p_l14168_48c718c48e_33)
                    value_36 = _roots.keep(value_35)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd(state, value_37)
                _roots.operands[-1].append(value_38)
                local_t2p_l14169_ccf6694267_38 = _roots.bind(_Cell(value_38))
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_40 = local_t2p_l14164_8a1271de37_0.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = local_t2p_l14169_ccf6694267_38.get()
                        _roots.operands[-1].append(value_41)
                        value_42 = local_t2p_l14165_1bad952889_1.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = local_t2p_l14166_3eb0924be4_2.get()
                        _roots.operands[-1].append(value_43)
                        with _roots.heap.scope_context:
                            try:
                                value_44 = _Vector([], 0)
                                local_t2p_l14170_31c0abe2ee_44 = _roots.bind(_Cell(value_44))
                            finally:
                                _roots.heap.poll()
                            value_46 = _roots.keep(local_t2p_l14170_31c0abe2ee_44)
                            value_47 = _roots.keep(value_46)
                        with _roots.heap.scope_context:
                            try:
                                value_48 = _Vector([], 0)
                                local_t2p_l14171_ab6ef25601_48 = _roots.bind(_Cell(value_48))
                            finally:
                                _roots.heap.poll()
                            value_50 = _roots.keep(local_t2p_l14171_ab6ef25601_48)
                            value_51 = _roots.keep(value_50)
                        value_52 = _Cell("default")
                        _roots.operands[-1].append(value_52)
                        value_53 = fn_t2p_rt_commonjs_esm_ts_syntheticCell_145_0b71d55342(state, value_52)
                        _roots.operands[-1].append(value_53)
                        with _roots.heap.scope_context:
                            try:
                                value_54 = _Vector([], 0)
                                local_t2p_l14172_6e36e1cdac_54 = _roots.bind(_Cell(value_54))
                            finally:
                                _roots.heap.poll()
                            value_56 = _roots.keep(local_t2p_l14172_6e36e1cdac_54)
                            value_57 = _roots.keep(value_56)
                        value_58 = _roots.keep(Type_t2p_rt_commonjs_esm_ts_CommonJsNamespace_fad93d6e4f(value_40, value_41, value_42, value_43, value_47, value_51, value_53, value_57, False, False))
                        local_t2p_l14173_bde726c18f_58 = _roots.bind(_Cell(value_58))
                    value_60 = _roots.keep(local_t2p_l14173_bde726c18f_58)
                    value_61 = _roots.keep(value_60)
                local_t2p_l14174_061acae868_61 = _roots.bind(_Cell(value_61))
            with _roots.heap.statement_context:
                value_63 = state.global_t2p_rt_commonjs_esm_ts_namespaces_880____985fe0e64c.get()
                _roots.operands[-1].append(value_63)
                if value_63 is None:
                    raise PortableFault(1, None)
                value_64 = value_63.get()
                _roots.operands[-1].append(value_64)
                value_65 = local_t2p_l14174_061acae868_61.get()
                _roots.operands[-1].append(value_65)
                value_66 = _roots.keep(value_64.capacity)
                try:
                    value_64.cells.append(_Cell(value_65))
                    value_67 = _roots.keep(len(value_64.cells))
                    value_64.capacity = value_66 if value_67 <= value_66 else max(value_67, max(1, value_66 * 2))
                    if value_64.capacity != value_66:
                        value_64.owner = object()
                except (MemoryError, OverflowError):
                    raise PortableFault(1, None)
            with _roots.heap.statement_context:
                value_68 = local_t2p_l14169_ccf6694267_38.get()
                _roots.operands[-1].append(value_68)
                value_69 = _Cell(value_68)
                _roots.operands[-1].append(value_69)
                def value_70():
                    def invoke():
                        return fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_338_a88322d551(state)
                    def clone():
                        return value_70()
                    return _Function(fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_338_a88322d551, invoke, clone, state._function_code(fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_338_a88322d551), (state, ))
                value_71 = _roots.keep(value_70())
                value_72 = _Cell(value_71)
                _roots.operands[-1].append(value_72)
                value_73 = local_t2p_l14174_061acae868_61.get()
                _roots.operands[-1].append(value_73)
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                def value_75(capture0):
                    def invoke():
                        return fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_339_9a5cb2995d(state, capture0)
                    def clone():
                        value_76 = capture0.get()
                        value_77 = _Cell(value_76)
                        return value_75(value_77)
                    return _Function(fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_339_9a5cb2995d, invoke, clone, state._function_code(fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_339_9a5cb2995d), (state, capture0,))
                value_78 = _roots.keep(value_75(value_74))
                value_79 = _Cell(value_78)
                _roots.operands[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_69, value_72, value_79)
            with _roots.heap.statement_context:
                value_81 = local_t2p_l14169_ccf6694267_38.get()
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                value_83 = local_t2p_l14174_061acae868_61.get()
                _roots.operands[-1].append(value_83)
                value_84 = _Cell(value_83)
                _roots.operands[-1].append(value_84)
                def value_85(capture0):
                    def invoke():
                        return fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_345_94c7fad45f(state, capture0)
                    def clone():
                        value_86 = capture0.get()
                        value_87 = _Cell(value_86)
                        return value_85(value_87)
                    return _Function(fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_345_94c7fad45f, invoke, clone, state._function_code(fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_345_94c7fad45f), (state, capture0,))
                value_88 = _roots.keep(value_85(value_84))
                value_89 = _Cell(value_88)
                _roots.operands[-1].append(value_89)
                def value_90():
                    def invoke():
                        return fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_351_a571c295f7(state)
                    def clone():
                        return value_90()
                    return _Function(fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_351_a571c295f7, invoke, clone, state._function_code(fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_351_a571c295f7), (state, ))
                value_91 = _roots.keep(value_90())
                value_92 = _Cell(value_91)
                _roots.operands[-1].append(value_92)
                value_93 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_82, value_89, value_92)
            try:
                value_94 = local_t2p_l14169_ccf6694267_38.get()
                _roots.operands[0].append(value_94)
                return value_94
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_141_61525f5ec6(state, local_t2p_l14175_b87644f682_0):
    "Generated function: fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_141_61525f5ec6"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_2 = local_t2p_l14175_b87644f682_0.get()
            _leaf_result = value_2
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l14175_b87644f682_0, _leaf_result))

def fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_338_a88322d551(state):
    "Generated function: fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_338_a88322d551"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l14176_8516813fe4_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l14176_8516813fe4_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_339_9a5cb2995d(state, local_t2p_l14177_fa3d7a9437_0) -> None:
    "Generated function: fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_339_9a5cb2995d"
    with state._heap.frame(state, (local_t2p_l14177_fa3d7a9437_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14177_fa3d7a9437_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_commonjs_esm_ts_evaluate_2415____d196257438(state, value_3)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_345_94c7fad45f(state, local_t2p_l14178_c2ae15c976_0):
    "Generated function: fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_345_94c7fad45f"
    with state._heap.frame(state, (local_t2p_l14178_c2ae15c976_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l14178_c2ae15c976_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = fn_t2p_rt_commonjs_esm_ts_prepare_1596____e178729bed(state, value_3)
            try:
                value_5 = local_t2p_l14178_c2ae15c976_0.get()
                if value_5 is None:
                    raise PortableFault(1, None)
                value_6 = value_5.get()
                value_7 = (value_6._fields[7].get() if value_6._addressed & (1 << 7) else value_6._fields[7])
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                _roots.heap.poll()
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_351_a571c295f7(state):
    "Generated function: fn_t2p_rt_commonjs_esm_ts_t2p_static_fn_351_a571c295f7"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l14179_21f4c2e4ce_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l14179_21f4c2e4ce_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_esm_ts_namespaces_880____e6d7e80215(state):
    "Generated function: fn_t2p_rt_commonjs_esm_ts_namespaces_880____e6d7e80215"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l45849_b8d928646a_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l45849_b8d928646a_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_commonjs_esm_ts_t2p_u7432705f7274_836a027cd6(state):
    "Generated function: fn_t2p_rt_commonjs_esm_ts_t2p_u7432705f7274_836a027cd6"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_commonjs_esm_ts_namespaces_880____e6d7e80215(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
