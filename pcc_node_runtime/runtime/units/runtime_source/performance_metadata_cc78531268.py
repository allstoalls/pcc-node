# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566373036353732363636663732366436313665363336353566366436353734363136343631373436313566373437335f7335303635373236363666373236643631366536333635353037323666373036353732373437393566333133343332"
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

class Type_t2p_rt_performance_metadata_ts_Performan_73a077535b(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566373036353732363636663732366436313665363336353566366436353734363136343631373436313566373437335f7335303635373236363666373236643631366536333635343637353665363337343639366636653566333333343336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(1)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(2)

    @property
    def _slot_constructible_6c7ee916d3(self):
        return self._cell(3)

class Type_t2p_rt_performance_metadata_ts_Performan_03c1c2dca2(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f753734333237303566373237343566373036353732363636663732366436313665363336353566366436353734363136343631373436313566373437335f73353036353732363636663732366436313665363336353533373936643632366636633566333433343337"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3):
        self._fields = [field0, field1, field2, field3]
        self._addressed = 0

    @property
    def _slot_role_4b168d88dc(self):
        return self._cell(0)

    @property
    def _slot_kind_0b27c158fe(self):
        return self._cell(1)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(2)

    @property
    def _slot_hasDescription_7f72b7d203(self):
        return self._cell(3)

def fn_t2p_rt_performance_metadata_ts_performan_f18201e613(state) -> float:
    "Generated function: fn_t2p_rt_performance_metadata_ts_performan_f18201e613"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 4.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_performance_metadata_ts_performan_af43493c71(state):
    "Generated function: fn_t2p_rt_performance_metadata_ts_performan_af43493c71"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_performance_metadata_ts_Performan_03c1c2dca2("target_events", "unique", "kEvents", True)
                                local_t2p_l9737_4abce5e651_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l9737_4abce5e651_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_performance_metadata_ts_Performan_03c1c2dca2("target_max", "unique", "events.maxEventTargetListeners", True)
                                local_t2p_l9738_8be0b7b034_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l9738_8be0b7b034_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_performance_metadata_ts_Performan_03c1c2dca2("target_warned", "unique", "events.maxEventTargetListenersWarned", True)
                                local_t2p_l9739_dace57e27e_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l9739_dace57e27e_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_performance_metadata_ts_Performan_03c1c2dca2("target_handlers", "unique", "kHandlers", True)
                                local_t2p_l9740_a895ada979_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l9740_a895ada979_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_performance_metadata_ts_Performan_03c1c2dca2("", "unique", "performance", True)
                                local_t2p_l9741_db6846ac31_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l9741_db6846ac31_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_performance_metadata_ts_Performan_03c1c2dca2("", "registry", "nodejs.util.inspect.custom", True)
                                local_t2p_l9742_57c01e29e9_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l9742_57c01e29e9_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_performance_metadata_ts_Performan_03c1c2dca2("", "well-known", "toStringTag", True)
                                local_t2p_l9743_260b7d964f_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l9743_260b7d964f_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35], 7))
                        local_t2p_l9744_f80982f2d5_36 = _roots.bind(_Cell(value_36))
                    value_38 = _roots.keep(local_t2p_l9744_f80982f2d5_36)
                    value_39 = _roots.keep(value_38)
                _roots.operands[0].append(value_39)
                return value_39
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_performance_metadata_ts_performan_c7a4e4c81f(state, local_t2p_l9745_7c50ace3a6_0):
    "Generated function: fn_t2p_rt_performance_metadata_ts_performan_c7a4e4c81f"
    with state._heap.frame(state, (local_t2p_l9745_7c50ace3a6_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9745_7c50ace3a6_0.get()
                value_3 = value_2 == "Performance"
                if value_3:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_4 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("Performance", 0.0, "class Performance extends EventTarget {\n  constructor() {\n    throw new ERR_ILLEGAL_CONSTRUCTOR();\n  }\n\n  [kInspect](depth, options) {\n    if (depth < 0) return this;\n\n    const opts = {\n      ...options,\n      depth: options.depth == null ? null : options.depth - 1,\n    };\n\n    return `Performance ${inspect({\n      nodeTiming: this.nodeTiming,\n      timeOrigin: this.timeOrigin,\n    }, opts)}`;\n  }\n\n  clearMarks(name = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (name !== undefined) {\n      name = `${name}`;\n    }\n    clearMarkTimings(name);\n    clearEntriesFromBuffer('mark', name);\n  }\n\n  clearMeasures(name = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (name !== undefined) {\n      name = `${name}`;\n    }\n    clearEntriesFromBuffer('measure', name);\n  }\n\n  clearResourceTimings(name = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (name !== undefined) {\n      name = `${name}`;\n    }\n    clearEntriesFromBuffer('resource', name);\n  }\n\n  getEntries() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return filterBufferMapByNameAndType();\n  }\n\n  getEntriesByName(name, type = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('name');\n    }\n    name = `${name}`;\n    if (type !== undefined) {\n      type = `${type}`;\n    }\n    return filterBufferMapByNameAndType(name, type);\n  }\n\n  getEntriesByType(type) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('type');\n    }\n    type = `${type}`;\n    return filterBufferMapByNameAndType(undefined, type);\n  }\n\n  mark(name, options = kEmptyObject) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('name');\n    }\n    return mark(name, options);\n  }\n\n  measure(name, startOrMeasureOptions = kEmptyObject, endMark = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('name');\n    }\n    return measure(name, startOrMeasureOptions, endMark);\n  }\n\n  now() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return now();\n  }\n\n  setResourceTimingBufferSize(maxSize) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('maxSize');\n    }\n    // unsigned long\n    maxSize = convertToInt('maxSize', maxSize, 32);\n    return setResourceTimingBufferSize(maxSize);\n  }\n\n  get timeOrigin() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return getTimeOriginTimestamp();\n  }\n\n  toJSON() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return {\n      nodeTiming: this.nodeTiming,\n      timeOrigin: this.timeOrigin,\n      eventLoopUtilization: this.eventLoopUtilization(),\n    };\n  }\n}", True)
                                local_t2p_l9746_e7eaa7a05d_4 = _roots.bind(_Cell(value_4))
                            finally:
                                _roots.heap.poll()
                            value_6 = _roots.keep(local_t2p_l9746_e7eaa7a05d_4)
                            value_7 = _roots.keep(value_6)
                        _roots.operands[0].append(value_7)
                        return value_7
                else:
                    pass
            with _roots.heap.statement_context:
                value_8 = local_t2p_l9745_7c50ace3a6_0.get()
                value_9 = value_8 == "Performance.prototype.constructor"
                if value_9:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_10 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("Performance", 0.0, "class Performance extends EventTarget {\n  constructor() {\n    throw new ERR_ILLEGAL_CONSTRUCTOR();\n  }\n\n  [kInspect](depth, options) {\n    if (depth < 0) return this;\n\n    const opts = {\n      ...options,\n      depth: options.depth == null ? null : options.depth - 1,\n    };\n\n    return `Performance ${inspect({\n      nodeTiming: this.nodeTiming,\n      timeOrigin: this.timeOrigin,\n    }, opts)}`;\n  }\n\n  clearMarks(name = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (name !== undefined) {\n      name = `${name}`;\n    }\n    clearMarkTimings(name);\n    clearEntriesFromBuffer('mark', name);\n  }\n\n  clearMeasures(name = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (name !== undefined) {\n      name = `${name}`;\n    }\n    clearEntriesFromBuffer('measure', name);\n  }\n\n  clearResourceTimings(name = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (name !== undefined) {\n      name = `${name}`;\n    }\n    clearEntriesFromBuffer('resource', name);\n  }\n\n  getEntries() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return filterBufferMapByNameAndType();\n  }\n\n  getEntriesByName(name, type = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('name');\n    }\n    name = `${name}`;\n    if (type !== undefined) {\n      type = `${type}`;\n    }\n    return filterBufferMapByNameAndType(name, type);\n  }\n\n  getEntriesByType(type) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('type');\n    }\n    type = `${type}`;\n    return filterBufferMapByNameAndType(undefined, type);\n  }\n\n  mark(name, options = kEmptyObject) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('name');\n    }\n    return mark(name, options);\n  }\n\n  measure(name, startOrMeasureOptions = kEmptyObject, endMark = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('name');\n    }\n    return measure(name, startOrMeasureOptions, endMark);\n  }\n\n  now() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return now();\n  }\n\n  setResourceTimingBufferSize(maxSize) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('maxSize');\n    }\n    // unsigned long\n    maxSize = convertToInt('maxSize', maxSize, 32);\n    return setResourceTimingBufferSize(maxSize);\n  }\n\n  get timeOrigin() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return getTimeOriginTimestamp();\n  }\n\n  toJSON() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return {\n      nodeTiming: this.nodeTiming,\n      timeOrigin: this.timeOrigin,\n      eventLoopUtilization: this.eventLoopUtilization(),\n    };\n  }\n}", True)
                                local_t2p_l9747_103827251b_10 = _roots.bind(_Cell(value_10))
                            finally:
                                _roots.heap.poll()
                            value_12 = _roots.keep(local_t2p_l9747_103827251b_10)
                            value_13 = _roots.keep(value_12)
                        _roots.operands[0].append(value_13)
                        return value_13
                else:
                    pass
            with _roots.heap.statement_context:
                value_14 = local_t2p_l9745_7c50ace3a6_0.get()
                value_15 = value_14 == "Performance.prototype.clearMarks"
                if value_15:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("clearMarks", 0.0, "clearMarks(name = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (name !== undefined) {\n      name = `${name}`;\n    }\n    clearMarkTimings(name);\n    clearEntriesFromBuffer('mark', name);\n  }", False)
                                local_t2p_l9748_fe5f4db511_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l9748_fe5f4db511_16)
                            value_19 = _roots.keep(value_18)
                        _roots.operands[0].append(value_19)
                        return value_19
                else:
                    pass
            with _roots.heap.statement_context:
                value_20 = local_t2p_l9745_7c50ace3a6_0.get()
                value_21 = value_20 == "Performance.prototype.clearMeasures"
                if value_21:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_22 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("clearMeasures", 0.0, "clearMeasures(name = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (name !== undefined) {\n      name = `${name}`;\n    }\n    clearEntriesFromBuffer('measure', name);\n  }", False)
                                local_t2p_l9749_a4987a6bda_22 = _roots.bind(_Cell(value_22))
                            finally:
                                _roots.heap.poll()
                            value_24 = _roots.keep(local_t2p_l9749_a4987a6bda_22)
                            value_25 = _roots.keep(value_24)
                        _roots.operands[0].append(value_25)
                        return value_25
                else:
                    pass
            with _roots.heap.statement_context:
                value_26 = local_t2p_l9745_7c50ace3a6_0.get()
                value_27 = value_26 == "Performance.prototype.clearResourceTimings"
                if value_27:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("clearResourceTimings", 0.0, "clearResourceTimings(name = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (name !== undefined) {\n      name = `${name}`;\n    }\n    clearEntriesFromBuffer('resource', name);\n  }", False)
                                local_t2p_l9750_00188bf2c8_28 = _roots.bind(_Cell(value_28))
                            finally:
                                _roots.heap.poll()
                            value_30 = _roots.keep(local_t2p_l9750_00188bf2c8_28)
                            value_31 = _roots.keep(value_30)
                        _roots.operands[0].append(value_31)
                        return value_31
                else:
                    pass
            with _roots.heap.statement_context:
                value_32 = local_t2p_l9745_7c50ace3a6_0.get()
                value_33 = value_32 == "Performance.prototype.getEntries"
                if value_33:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_34 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("getEntries", 0.0, "getEntries() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return filterBufferMapByNameAndType();\n  }", False)
                                local_t2p_l9751_5ae3392702_34 = _roots.bind(_Cell(value_34))
                            finally:
                                _roots.heap.poll()
                            value_36 = _roots.keep(local_t2p_l9751_5ae3392702_34)
                            value_37 = _roots.keep(value_36)
                        _roots.operands[0].append(value_37)
                        return value_37
                else:
                    pass
            with _roots.heap.statement_context:
                value_38 = local_t2p_l9745_7c50ace3a6_0.get()
                value_39 = value_38 == "Performance.prototype.getEntriesByName"
                if value_39:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_40 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("getEntriesByName", 1.0, "getEntriesByName(name, type = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('name');\n    }\n    name = `${name}`;\n    if (type !== undefined) {\n      type = `${type}`;\n    }\n    return filterBufferMapByNameAndType(name, type);\n  }", False)
                                local_t2p_l9752_bf661d5525_40 = _roots.bind(_Cell(value_40))
                            finally:
                                _roots.heap.poll()
                            value_42 = _roots.keep(local_t2p_l9752_bf661d5525_40)
                            value_43 = _roots.keep(value_42)
                        _roots.operands[0].append(value_43)
                        return value_43
                else:
                    pass
            with _roots.heap.statement_context:
                value_44 = local_t2p_l9745_7c50ace3a6_0.get()
                value_45 = value_44 == "Performance.prototype.getEntriesByType"
                if value_45:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("getEntriesByType", 1.0, "getEntriesByType(type) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('type');\n    }\n    type = `${type}`;\n    return filterBufferMapByNameAndType(undefined, type);\n  }", False)
                                local_t2p_l9753_a594321d88_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l9753_a594321d88_46)
                            value_49 = _roots.keep(value_48)
                        _roots.operands[0].append(value_49)
                        return value_49
                else:
                    pass
            with _roots.heap.statement_context:
                value_50 = local_t2p_l9745_7c50ace3a6_0.get()
                value_51 = value_50 == "Performance.prototype.mark"
                if value_51:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_52 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("mark", 1.0, "mark(name, options = kEmptyObject) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('name');\n    }\n    return mark(name, options);\n  }", False)
                                local_t2p_l9754_03fd90a20b_52 = _roots.bind(_Cell(value_52))
                            finally:
                                _roots.heap.poll()
                            value_54 = _roots.keep(local_t2p_l9754_03fd90a20b_52)
                            value_55 = _roots.keep(value_54)
                        _roots.operands[0].append(value_55)
                        return value_55
                else:
                    pass
            with _roots.heap.statement_context:
                value_56 = local_t2p_l9745_7c50ace3a6_0.get()
                value_57 = value_56 == "Performance.prototype.measure"
                if value_57:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_58 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("measure", 1.0, "measure(name, startOrMeasureOptions = kEmptyObject, endMark = undefined) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('name');\n    }\n    return measure(name, startOrMeasureOptions, endMark);\n  }", False)
                                local_t2p_l9755_0085091bf3_58 = _roots.bind(_Cell(value_58))
                            finally:
                                _roots.heap.poll()
                            value_60 = _roots.keep(local_t2p_l9755_0085091bf3_58)
                            value_61 = _roots.keep(value_60)
                        _roots.operands[0].append(value_61)
                        return value_61
                else:
                    pass
            with _roots.heap.statement_context:
                value_62 = local_t2p_l9745_7c50ace3a6_0.get()
                value_63 = value_62 == "Performance.prototype.now"
                if value_63:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_64 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("now", 0.0, "now() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return now();\n  }", False)
                                local_t2p_l9756_ff7bb24b63_64 = _roots.bind(_Cell(value_64))
                            finally:
                                _roots.heap.poll()
                            value_66 = _roots.keep(local_t2p_l9756_ff7bb24b63_64)
                            value_67 = _roots.keep(value_66)
                        _roots.operands[0].append(value_67)
                        return value_67
                else:
                    pass
            with _roots.heap.statement_context:
                value_68 = local_t2p_l9745_7c50ace3a6_0.get()
                value_69 = value_68 == "Performance.prototype.setResourceTimingBufferSize"
                if value_69:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_70 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("setResourceTimingBufferSize", 1.0, "setResourceTimingBufferSize(maxSize) {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    if (arguments.length === 0) {\n      throw new ERR_MISSING_ARGS('maxSize');\n    }\n    // unsigned long\n    maxSize = convertToInt('maxSize', maxSize, 32);\n    return setResourceTimingBufferSize(maxSize);\n  }", False)
                                local_t2p_l9757_d242948c32_70 = _roots.bind(_Cell(value_70))
                            finally:
                                _roots.heap.poll()
                            value_72 = _roots.keep(local_t2p_l9757_d242948c32_70)
                            value_73 = _roots.keep(value_72)
                        _roots.operands[0].append(value_73)
                        return value_73
                else:
                    pass
            with _roots.heap.statement_context:
                value_74 = local_t2p_l9745_7c50ace3a6_0.get()
                value_75 = value_74 == "Performance.prototype.timeOrigin:get"
                if value_75:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("get timeOrigin", 0.0, "get timeOrigin() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return getTimeOriginTimestamp();\n  }", False)
                                local_t2p_l9758_5513250c55_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l9758_5513250c55_76)
                            value_79 = _roots.keep(value_78)
                        _roots.operands[0].append(value_79)
                        return value_79
                else:
                    pass
            with _roots.heap.statement_context:
                value_80 = local_t2p_l9745_7c50ace3a6_0.get()
                value_81 = value_80 == "Performance.prototype.toJSON"
                if value_81:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_82 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("toJSON", 0.0, "toJSON() {\n    validateThisInternalField(this, kPerformanceBrand, 'Performance');\n    return {\n      nodeTiming: this.nodeTiming,\n      timeOrigin: this.timeOrigin,\n      eventLoopUtilization: this.eventLoopUtilization(),\n    };\n  }", False)
                                local_t2p_l9759_ac07cf291e_82 = _roots.bind(_Cell(value_82))
                            finally:
                                _roots.heap.poll()
                            value_84 = _roots.keep(local_t2p_l9759_ac07cf291e_82)
                            value_85 = _roots.keep(value_84)
                        _roots.operands[0].append(value_85)
                        return value_85
                else:
                    pass
            with _roots.heap.statement_context:
                value_86 = local_t2p_l9745_7c50ace3a6_0.get()
                value_87 = value_86 == "Performance.prototype.eventLoopUtilization"
                if value_87:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_88 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("eventLoopUtilization", 2.0, "function eventLoopUtilization(util1, util2) {\n  // Get the original milestone timestamps that calculated from the beginning\n  // of the process.\n  return internalEventLoopUtilization(\n    milestones[NODE_PERFORMANCE_MILESTONE_LOOP_START] / 1e6,\n    loopIdleTime(),\n    util1,\n    util2,\n  );\n}", True)
                                local_t2p_l9760_a6f4ea1704_88 = _roots.bind(_Cell(value_88))
                            finally:
                                _roots.heap.poll()
                            value_90 = _roots.keep(local_t2p_l9760_a6f4ea1704_88)
                            value_91 = _roots.keep(value_90)
                        _roots.operands[0].append(value_91)
                        return value_91
                else:
                    pass
            with _roots.heap.statement_context:
                value_92 = local_t2p_l9745_7c50ace3a6_0.get()
                value_93 = value_92 == "Performance.prototype.markResourceTiming"
                if value_93:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_94 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("markResourceTiming", 7.0, "function markResourceTiming(\n  timingInfo,\n  requestedUrl,\n  initiatorType,\n  global,\n  cacheMode,\n  bodyInfo,\n  responseStatus,\n  deliveryType = '',\n) {\n  // https://w3c.github.io/resource-timing/#dfn-setup-the-resource-timing-entry\n  assert(\n    cacheMode === '' || cacheMode === 'local',\n    'cache must be an empty string or \\'local\\'',\n  );\n  const resource = createPerformanceResourceTiming(\n    requestedUrl,\n    initiatorType,\n    timingInfo,\n    cacheMode,\n    bodyInfo,\n    responseStatus,\n    deliveryType,\n  );\n\n  enqueue(resource);\n  bufferResourceTiming(resource);\n  return resource;\n}", True)
                                local_t2p_l9761_27eb053c94_94 = _roots.bind(_Cell(value_94))
                            finally:
                                _roots.heap.poll()
                            value_96 = _roots.keep(local_t2p_l9761_27eb053c94_94)
                            value_97 = _roots.keep(value_96)
                        _roots.operands[0].append(value_97)
                        return value_97
                else:
                    pass
            with _roots.heap.statement_context:
                value_98 = local_t2p_l9745_7c50ace3a6_0.get()
                value_99 = value_98 == "Performance.prototype.timerify"
                if value_99:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_100 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("timerify", 1.0, "function timerify(fn, options = kEmptyObject) {\n  validateFunction(fn, 'fn');\n\n  validateObject(options, 'options');\n  const {\n    histogram,\n  } = options;\n\n  if (histogram !== undefined &&\n      (!isHistogram(histogram) || typeof histogram.record !== 'function')) {\n    throw new ERR_INVALID_ARG_TYPE(\n      'options.histogram',\n      'RecordableHistogram',\n      histogram);\n  }\n\n  function timerified(...args) {\n    const isConstructorCall = new.target !== undefined;\n    const start = now();\n    const result = isConstructorCall ?\n      ReflectConstruct(fn, args, fn) :\n      ReflectApply(fn, this, args);\n    if (!isConstructorCall && typeof result?.finally === 'function') {\n      return result.finally(\n        FunctionPrototypeBind(\n          processComplete,\n          result,\n          fn.name,\n          start,\n          args,\n          histogram));\n    }\n    processComplete(fn.name, start, args, histogram);\n    return result;\n  }\n\n  ObjectDefineProperties(timerified, {\n    length: {\n      __proto__: null,\n      configurable: false,\n      enumerable: true,\n      value: fn.length,\n    },\n    name: {\n      __proto__: null,\n      configurable: false,\n      enumerable: true,\n      value: `timerified ${fn.name}`,\n    },\n  });\n\n  return timerified;\n}", True)
                                local_t2p_l9762_e203e9af05_100 = _roots.bind(_Cell(value_100))
                            finally:
                                _roots.heap.poll()
                            value_102 = _roots.keep(local_t2p_l9762_e203e9af05_100)
                            value_103 = _roots.keep(value_102)
                        _roots.operands[0].append(value_103)
                        return value_103
                else:
                    pass
            with _roots.heap.statement_context:
                value_104 = local_t2p_l9745_7c50ace3a6_0.get()
                value_105 = value_104 == "Performance.prototype.onresourcetimingbufferfull:get"
                if value_105:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("get onresourcetimingbufferfull", 0.0, "function get() {\n    validateThisInternalField(this, kHandlers, 'EventTarget');\n    return this[kHandlers]?.get(event)?.handler ?? null;\n  }", True)
                                local_t2p_l9763_da2f1b2650_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l9763_da2f1b2650_106)
                            value_109 = _roots.keep(value_108)
                        _roots.operands[0].append(value_109)
                        return value_109
                else:
                    pass
            with _roots.heap.statement_context:
                value_110 = local_t2p_l9745_7c50ace3a6_0.get()
                value_111 = value_110 == "Performance.prototype.onresourcetimingbufferfull:set"
                if value_111:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_112 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("set onresourcetimingbufferfull", 1.0, "function set(value) {\n    validateThisInternalField(this, kHandlers, 'EventTarget');\n    let wrappedHandler = this[kHandlers]?.get(event);\n    if (wrappedHandler) {\n      if (typeof wrappedHandler.handler === 'function') {\n        this[kEvents].get(event).size--;\n        const size = this[kEvents].get(event).size;\n        this[kRemoveListener](size, event, wrappedHandler.handler, false);\n      }\n      wrappedHandler.handler = value;\n      if (typeof wrappedHandler.handler === 'function') {\n        this[kEvents].get(event).size++;\n        const size = this[kEvents].get(event).size;\n        this[kNewListener](size, event, value, false, false, false, false);\n      }\n    } else {\n      wrappedHandler = makeEventHandler(value);\n      this.addEventListener(event, wrappedHandler);\n    }\n    this[kHandlers].set(event, wrappedHandler);\n  }", True)
                                local_t2p_l9764_447089409e_112 = _roots.bind(_Cell(value_112))
                            finally:
                                _roots.heap.poll()
                            value_114 = _roots.keep(local_t2p_l9764_447089409e_112)
                            value_115 = _roots.keep(value_114)
                        _roots.operands[0].append(value_115)
                        return value_115
                else:
                    pass
            with _roots.heap.statement_context:
                value_116 = local_t2p_l9745_7c50ace3a6_0.get()
                value_117 = value_116 == "Performance.prototype.nodejs.util.inspect.custom"
                if value_117:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_118 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("[nodejs.util.inspect.custom]", 2.0, "[kInspect](depth, options) {\n    if (depth < 0) return this;\n\n    const opts = {\n      ...options,\n      depth: options.depth == null ? null : options.depth - 1,\n    };\n\n    return `Performance ${inspect({\n      nodeTiming: this.nodeTiming,\n      timeOrigin: this.timeOrigin,\n    }, opts)}`;\n  }", False)
                                local_t2p_l9765_25bb84e65b_118 = _roots.bind(_Cell(value_118))
                            finally:
                                _roots.heap.poll()
                            value_120 = _roots.keep(local_t2p_l9765_25bb84e65b_118)
                            value_121 = _roots.keep(value_120)
                        _roots.operands[0].append(value_121)
                        return value_121
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_122 = Type_t2p_rt_performance_metadata_ts_Performan_73a077535b("", 0.0, "", False)
                        local_t2p_l9766_f189a9320f_122 = _roots.bind(_Cell(value_122))
                    finally:
                        _roots.heap.poll()
                    value_124 = _roots.keep(local_t2p_l9766_f189a9320f_122)
                    value_125 = _roots.keep(value_124)
                _roots.operands[0].append(value_125)
                return value_125
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_rt_performance_metadata_ts_performan_70ae1b5d5c = False
def fn_t2p_rt_performance_metadata_ts_performan_70ae1b5d5c(state, local_t2p_l9767_67eb9e8139_0):
    "Generated function: fn_t2p_rt_performance_metadata_ts_performan_70ae1b5d5c"
    global _linked_fn_t2p_rt_performance_metadata_ts_performan_70ae1b5d5c, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_rt_performance_metadata_ts_performan_70ae1b5d5c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_rt_performance_metadata_ts_performan_70ae1b5d5c = True
    with state._heap.frame(state, (local_t2p_l9767_67eb9e8139_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l9767_67eb9e8139_0.get()
                value_3 = value_2 == "Performance.instance"
                if value_3:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_5 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("", 0.0, True, True, True, False, False, value_4, "", "", "")
                                        local_t2p_l9768_1be460a913_5 = _roots.bind(_Cell(value_5))
                                    finally:
                                        _roots.heap.poll()
                                    value_7 = _roots.keep(local_t2p_l9768_1be460a913_5)
                                    value_8 = _roots.keep(value_7)
                                value_9 = _Cell(value_8)
                                _roots.operands[-1].append(value_9)
                                with _roots.heap.scope_context:
                                    try:
                                        value_10 = 10.0
                                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_10,))
                                        value_12 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("", 1.0, True, True, True, False, True, value_11, "", "", "")
                                        local_t2p_l9769_c4fa0fa18c_12 = _roots.bind(_Cell(value_12))
                                    finally:
                                        _roots.heap.poll()
                                    value_14 = _roots.keep(local_t2p_l9769_c4fa0fa18c_12)
                                    value_15 = _roots.keep(value_14)
                                value_16 = _Cell(value_15)
                                _roots.operands[-1].append(value_16)
                                with _roots.heap.scope_context:
                                    try:
                                        value_17 = False
                                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_17,))
                                        value_19 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("", 2.0, True, True, True, False, True, value_18, "", "", "")
                                        local_t2p_l9770_deafe5c604_19 = _roots.bind(_Cell(value_19))
                                    finally:
                                        _roots.heap.poll()
                                    value_21 = _roots.keep(local_t2p_l9770_deafe5c604_19)
                                    value_22 = _roots.keep(value_21)
                                value_23 = _Cell(value_22)
                                _roots.operands[-1].append(value_23)
                                with _roots.heap.scope_context:
                                    try:
                                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_25 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("", 3.0, True, True, True, False, False, value_24, "", "", "")
                                        local_t2p_l9771_7224802c1d_25 = _roots.bind(_Cell(value_25))
                                    finally:
                                        _roots.heap.poll()
                                    value_27 = _roots.keep(local_t2p_l9771_7224802c1d_25)
                                    value_28 = _roots.keep(value_27)
                                value_29 = _Cell(value_28)
                                _roots.operands[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    try:
                                        value_30 = True
                                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_30,))
                                        value_32 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("", 4.0, True, True, True, False, True, value_31, "", "", "")
                                        local_t2p_l9772_20fd3d877c_32 = _roots.bind(_Cell(value_32))
                                    finally:
                                        _roots.heap.poll()
                                    value_34 = _roots.keep(local_t2p_l9772_20fd3d877c_32)
                                    value_35 = _roots.keep(value_34)
                                value_36 = _Cell(value_35)
                                _roots.operands[-1].append(value_36)
                                value_37 = _roots.keep(_Vector([value_9, value_16, value_23, value_29, value_36], 5))
                                local_t2p_l9773_92bdf34dfe_37 = _roots.bind(_Cell(value_37))
                            value_39 = _roots.keep(local_t2p_l9773_92bdf34dfe_37)
                            value_40 = _roots.keep(value_39)
                        _roots.operands[0].append(value_40)
                        return value_40
                else:
                    pass
            with _roots.heap.statement_context:
                value_41 = local_t2p_l9767_67eb9e8139_0.get()
                value_42 = value_41 == "Performance"
                if value_42:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = -(1.0)
                                        value_44 = 0.0
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_44,))
                                        value_46 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("length", value_43, False, True, False, False, True, value_45, "", "", "")
                                        local_t2p_l9774_ec9818bdb9_46 = _roots.bind(_Cell(value_46))
                                    finally:
                                        _roots.heap.poll()
                                    value_48 = _roots.keep(local_t2p_l9774_ec9818bdb9_46)
                                    value_49 = _roots.keep(value_48)
                                value_50 = _Cell(value_49)
                                _roots.operands[-1].append(value_50)
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = -(1.0)
                                        value_52 = "Performance"
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_52,))
                                        value_54 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("name", value_51, False, True, False, False, True, value_53, "", "", "")
                                        local_t2p_l9775_25ed6fb8b7_54 = _roots.bind(_Cell(value_54))
                                    finally:
                                        _roots.heap.poll()
                                    value_56 = _roots.keep(local_t2p_l9775_25ed6fb8b7_54)
                                    value_57 = _roots.keep(value_56)
                                value_58 = _Cell(value_57)
                                _roots.operands[-1].append(value_58)
                                with _roots.heap.scope_context:
                                    try:
                                        value_59 = -(1.0)
                                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_61 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("prototype", value_59, False, False, False, False, False, value_60, "", "", "")
                                        local_t2p_l9776_2e6d505ebc_61 = _roots.bind(_Cell(value_61))
                                    finally:
                                        _roots.heap.poll()
                                    value_63 = _roots.keep(local_t2p_l9776_2e6d505ebc_61)
                                    value_64 = _roots.keep(value_63)
                                value_65 = _Cell(value_64)
                                _roots.operands[-1].append(value_65)
                                value_66 = _roots.keep(_Vector([value_50, value_58, value_65], 3))
                                local_t2p_l9777_a4b71ba8ba_66 = _roots.bind(_Cell(value_66))
                            value_68 = _roots.keep(local_t2p_l9777_a4b71ba8ba_66)
                            value_69 = _roots.keep(value_68)
                        _roots.operands[0].append(value_69)
                        return value_69
                else:
                    pass
            with _roots.heap.statement_context:
                value_70 = local_t2p_l9767_67eb9e8139_0.get()
                value_71 = value_70 == "Performance.prototype"
                if value_71:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_72 = -(1.0)
                                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_74 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("constructor", value_72, False, True, True, False, False, value_73, "Performance.prototype.constructor", "", "")
                                        local_t2p_l9778_9fe889e0e9_74 = _roots.bind(_Cell(value_74))
                                    finally:
                                        _roots.heap.poll()
                                    value_76 = _roots.keep(local_t2p_l9778_9fe889e0e9_74)
                                    value_77 = _roots.keep(value_76)
                                value_78 = _Cell(value_77)
                                _roots.operands[-1].append(value_78)
                                with _roots.heap.scope_context:
                                    try:
                                        value_79 = -(1.0)
                                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_81 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("clearMarks", value_79, True, True, True, False, False, value_80, "Performance.prototype.clearMarks", "", "")
                                        local_t2p_l9779_487c66c7be_81 = _roots.bind(_Cell(value_81))
                                    finally:
                                        _roots.heap.poll()
                                    value_83 = _roots.keep(local_t2p_l9779_487c66c7be_81)
                                    value_84 = _roots.keep(value_83)
                                value_85 = _Cell(value_84)
                                _roots.operands[-1].append(value_85)
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = -(1.0)
                                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_88 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("clearMeasures", value_86, True, True, True, False, False, value_87, "Performance.prototype.clearMeasures", "", "")
                                        local_t2p_l9780_76143c7b82_88 = _roots.bind(_Cell(value_88))
                                    finally:
                                        _roots.heap.poll()
                                    value_90 = _roots.keep(local_t2p_l9780_76143c7b82_88)
                                    value_91 = _roots.keep(value_90)
                                value_92 = _Cell(value_91)
                                _roots.operands[-1].append(value_92)
                                with _roots.heap.scope_context:
                                    try:
                                        value_93 = -(1.0)
                                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_95 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("clearResourceTimings", value_93, True, True, True, False, False, value_94, "Performance.prototype.clearResourceTimings", "", "")
                                        local_t2p_l9781_67d1aea6da_95 = _roots.bind(_Cell(value_95))
                                    finally:
                                        _roots.heap.poll()
                                    value_97 = _roots.keep(local_t2p_l9781_67d1aea6da_95)
                                    value_98 = _roots.keep(value_97)
                                value_99 = _Cell(value_98)
                                _roots.operands[-1].append(value_99)
                                with _roots.heap.scope_context:
                                    try:
                                        value_100 = -(1.0)
                                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_102 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("getEntries", value_100, True, True, True, False, False, value_101, "Performance.prototype.getEntries", "", "")
                                        local_t2p_l9782_62e71d0281_102 = _roots.bind(_Cell(value_102))
                                    finally:
                                        _roots.heap.poll()
                                    value_104 = _roots.keep(local_t2p_l9782_62e71d0281_102)
                                    value_105 = _roots.keep(value_104)
                                value_106 = _Cell(value_105)
                                _roots.operands[-1].append(value_106)
                                with _roots.heap.scope_context:
                                    try:
                                        value_107 = -(1.0)
                                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_109 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("getEntriesByName", value_107, True, True, True, False, False, value_108, "Performance.prototype.getEntriesByName", "", "")
                                        local_t2p_l9783_26704eb6eb_109 = _roots.bind(_Cell(value_109))
                                    finally:
                                        _roots.heap.poll()
                                    value_111 = _roots.keep(local_t2p_l9783_26704eb6eb_109)
                                    value_112 = _roots.keep(value_111)
                                value_113 = _Cell(value_112)
                                _roots.operands[-1].append(value_113)
                                with _roots.heap.scope_context:
                                    try:
                                        value_114 = -(1.0)
                                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_116 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("getEntriesByType", value_114, True, True, True, False, False, value_115, "Performance.prototype.getEntriesByType", "", "")
                                        local_t2p_l9784_1ac35565d4_116 = _roots.bind(_Cell(value_116))
                                    finally:
                                        _roots.heap.poll()
                                    value_118 = _roots.keep(local_t2p_l9784_1ac35565d4_116)
                                    value_119 = _roots.keep(value_118)
                                value_120 = _Cell(value_119)
                                _roots.operands[-1].append(value_120)
                                with _roots.heap.scope_context:
                                    try:
                                        value_121 = -(1.0)
                                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_123 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("mark", value_121, True, True, True, False, False, value_122, "Performance.prototype.mark", "", "")
                                        local_t2p_l9785_6348396566_123 = _roots.bind(_Cell(value_123))
                                    finally:
                                        _roots.heap.poll()
                                    value_125 = _roots.keep(local_t2p_l9785_6348396566_123)
                                    value_126 = _roots.keep(value_125)
                                value_127 = _Cell(value_126)
                                _roots.operands[-1].append(value_127)
                                with _roots.heap.scope_context:
                                    try:
                                        value_128 = -(1.0)
                                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_130 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("measure", value_128, True, True, True, False, False, value_129, "Performance.prototype.measure", "", "")
                                        local_t2p_l9786_da2b75cd23_130 = _roots.bind(_Cell(value_130))
                                    finally:
                                        _roots.heap.poll()
                                    value_132 = _roots.keep(local_t2p_l9786_da2b75cd23_130)
                                    value_133 = _roots.keep(value_132)
                                value_134 = _Cell(value_133)
                                _roots.operands[-1].append(value_134)
                                with _roots.heap.scope_context:
                                    try:
                                        value_135 = -(1.0)
                                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_137 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("now", value_135, True, True, True, False, False, value_136, "Performance.prototype.now", "", "")
                                        local_t2p_l9787_d835d58847_137 = _roots.bind(_Cell(value_137))
                                    finally:
                                        _roots.heap.poll()
                                    value_139 = _roots.keep(local_t2p_l9787_d835d58847_137)
                                    value_140 = _roots.keep(value_139)
                                value_141 = _Cell(value_140)
                                _roots.operands[-1].append(value_141)
                                with _roots.heap.scope_context:
                                    try:
                                        value_142 = -(1.0)
                                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_144 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("setResourceTimingBufferSize", value_142, True, True, True, False, False, value_143, "Performance.prototype.setResourceTimingBufferSize", "", "")
                                        local_t2p_l9788_7c5980a6d3_144 = _roots.bind(_Cell(value_144))
                                    finally:
                                        _roots.heap.poll()
                                    value_146 = _roots.keep(local_t2p_l9788_7c5980a6d3_144)
                                    value_147 = _roots.keep(value_146)
                                value_148 = _Cell(value_147)
                                _roots.operands[-1].append(value_148)
                                with _roots.heap.scope_context:
                                    try:
                                        value_149 = -(1.0)
                                        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_151 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("timeOrigin", value_149, True, True, False, True, False, value_150, "", "Performance.prototype.timeOrigin:get", "")
                                        local_t2p_l9789_1cdde549d6_151 = _roots.bind(_Cell(value_151))
                                    finally:
                                        _roots.heap.poll()
                                    value_153 = _roots.keep(local_t2p_l9789_1cdde549d6_151)
                                    value_154 = _roots.keep(value_153)
                                value_155 = _Cell(value_154)
                                _roots.operands[-1].append(value_155)
                                with _roots.heap.scope_context:
                                    try:
                                        value_156 = -(1.0)
                                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_158 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("toJSON", value_156, True, True, True, False, False, value_157, "Performance.prototype.toJSON", "", "")
                                        local_t2p_l9790_22bc2a6cae_158 = _roots.bind(_Cell(value_158))
                                    finally:
                                        _roots.heap.poll()
                                    value_160 = _roots.keep(local_t2p_l9790_22bc2a6cae_158)
                                    value_161 = _roots.keep(value_160)
                                value_162 = _Cell(value_161)
                                _roots.operands[-1].append(value_162)
                                with _roots.heap.scope_context:
                                    try:
                                        value_163 = -(1.0)
                                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_165 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("eventLoopUtilization", value_163, False, True, True, False, False, value_164, "Performance.prototype.eventLoopUtilization", "", "")
                                        local_t2p_l9791_49385a17cf_165 = _roots.bind(_Cell(value_165))
                                    finally:
                                        _roots.heap.poll()
                                    value_167 = _roots.keep(local_t2p_l9791_49385a17cf_165)
                                    value_168 = _roots.keep(value_167)
                                value_169 = _Cell(value_168)
                                _roots.operands[-1].append(value_169)
                                with _roots.heap.scope_context:
                                    try:
                                        value_170 = -(1.0)
                                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_172 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("nodeTiming", value_170, False, True, True, False, False, value_171, "", "", "")
                                        local_t2p_l9792_dfd6582b4b_172 = _roots.bind(_Cell(value_172))
                                    finally:
                                        _roots.heap.poll()
                                    value_174 = _roots.keep(local_t2p_l9792_dfd6582b4b_172)
                                    value_175 = _roots.keep(value_174)
                                value_176 = _Cell(value_175)
                                _roots.operands[-1].append(value_176)
                                with _roots.heap.scope_context:
                                    try:
                                        value_177 = -(1.0)
                                        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_179 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("markResourceTiming", value_177, False, True, True, False, False, value_178, "Performance.prototype.markResourceTiming", "", "")
                                        local_t2p_l9793_65d8387f02_179 = _roots.bind(_Cell(value_179))
                                    finally:
                                        _roots.heap.poll()
                                    value_181 = _roots.keep(local_t2p_l9793_65d8387f02_179)
                                    value_182 = _roots.keep(value_181)
                                value_183 = _Cell(value_182)
                                _roots.operands[-1].append(value_183)
                                with _roots.heap.scope_context:
                                    try:
                                        value_184 = -(1.0)
                                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_186 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("timerify", value_184, False, True, True, False, False, value_185, "Performance.prototype.timerify", "", "")
                                        local_t2p_l9794_a914788679_186 = _roots.bind(_Cell(value_186))
                                    finally:
                                        _roots.heap.poll()
                                    value_188 = _roots.keep(local_t2p_l9794_a914788679_186)
                                    value_189 = _roots.keep(value_188)
                                value_190 = _Cell(value_189)
                                _roots.operands[-1].append(value_190)
                                with _roots.heap.scope_context:
                                    try:
                                        value_191 = -(1.0)
                                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_193 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("onresourcetimingbufferfull", value_191, True, True, False, True, False, value_192, "", "Performance.prototype.onresourcetimingbufferfull:get", "Performance.prototype.onresourcetimingbufferfull:set")
                                        local_t2p_l9795_4b83474a23_193 = _roots.bind(_Cell(value_193))
                                    finally:
                                        _roots.heap.poll()
                                    value_195 = _roots.keep(local_t2p_l9795_4b83474a23_193)
                                    value_196 = _roots.keep(value_195)
                                value_197 = _Cell(value_196)
                                _roots.operands[-1].append(value_197)
                                with _roots.heap.scope_context:
                                    try:
                                        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                        value_199 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("", 5.0, False, True, True, False, False, value_198, "Performance.prototype.nodejs.util.inspect.custom", "", "")
                                        local_t2p_l9796_af8b4af8c9_199 = _roots.bind(_Cell(value_199))
                                    finally:
                                        _roots.heap.poll()
                                    value_201 = _roots.keep(local_t2p_l9796_af8b4af8c9_199)
                                    value_202 = _roots.keep(value_201)
                                value_203 = _Cell(value_202)
                                _roots.operands[-1].append(value_203)
                                with _roots.heap.scope_context:
                                    try:
                                        value_204 = "Performance"
                                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_204,))
                                        value_206 = Type_t2p_rt_performance_metadata_ts_Performan_ba406bb0a0("", 6.0, False, True, False, False, True, value_205, "", "", "")
                                        local_t2p_l9797_14f53df20c_206 = _roots.bind(_Cell(value_206))
                                    finally:
                                        _roots.heap.poll()
                                    value_208 = _roots.keep(local_t2p_l9797_14f53df20c_206)
                                    value_209 = _roots.keep(value_208)
                                value_210 = _Cell(value_209)
                                _roots.operands[-1].append(value_210)
                                value_211 = _roots.keep(_Vector([value_78, value_85, value_92, value_99, value_106, value_113, value_120, value_127, value_134, value_141, value_148, value_155, value_162, value_169, value_176, value_183, value_190, value_197, value_203, value_210], 20))
                                local_t2p_l9798_e64dfe485d_211 = _roots.bind(_Cell(value_211))
                            value_213 = _roots.keep(local_t2p_l9798_e64dfe485d_211)
                            value_214 = _roots.keep(value_213)
                        _roots.operands[0].append(value_214)
                        return value_214
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_215 = _Vector([], 0)
                        local_t2p_l9799_4f82787447_215 = _roots.bind(_Cell(value_215))
                    finally:
                        _roots.heap.poll()
                    value_217 = _roots.keep(local_t2p_l9799_4f82787447_215)
                    value_218 = _roots.keep(value_217)
                _roots.operands[0].append(value_218)
                return value_218
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_performance_metadata_ts_t2p_inert_d497987646(state) -> None:
    "Generated function: fn_t2p_rt_performance_metadata_ts_t2p_inert_d497987646"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
