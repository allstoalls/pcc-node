# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566363637333566373337343631373437333566366436353734363136343631373436313566373437335f73353337343631373437333464363537343638366636343566333133303338"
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

class Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566363637333566373337343631373437333566366436353734363136343631373436313566373437335f7335333734363137343733353037323666373036353732373437393566333133393339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6, field7):
        self._fields = [field0, field1, field2, field3, field4, field5, field6, field7]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(1)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(2)

    @property
    def _slot_writable_6ebd0a2e7f(self):
        return self._cell(3)

    @property
    def _slot_accessor_4fc565ab79(self):
        return self._cell(4)

    @property
    def _slot_method_5b7e6bf2dc(self):
        return self._cell(5)

    @property
    def _slot_getter_d665a09c95(self):
        return self._cell(6)

    @property
    def _slot_setter_bab6f4cdfe(self):
        return self._cell(7)

class Type_t2p_rt_node_fs_stats_metadata_ts_StatsKi_584e4932b1(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f75373433323730356637323734356636653666363436353566363637333566373337343631373437333566366436353734363136343631373436313566373437335f73353337343631373437333462363936653634356633323336333133333339"
    __slots__ = ()

    def __init__(self, field0, field1):
        self._fields = [field0, field1]
        self._addressed = 0

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(0)

    @property
    def _slot_value_cd42404d52(self):
        return self._cell(1)

def fn_t2p_rt_node_fs_stats_metadata_ts_nodeSta_aafcd794de(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_nodeSta_aafcd794de"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("Stats", 14.0, "function Stats(dev, mode, nlink, uid, gid, rdev, blksize,\n               ino, size, blocks,\n               atimeMs, mtimeMs, ctimeMs, birthtimeMs) {\n  FunctionPrototypeCall(StatsBase, this, dev, mode, nlink, uid, gid, rdev,\n                        blksize, ino, size, blocks);\n  this.atimeMs = atimeMs;\n  this.mtimeMs = mtimeMs;\n  this.ctimeMs = ctimeMs;\n  this.birthtimeMs = birthtimeMs;\n}", True)
                                        local_t2p_l46051_d2e520ac73_1 = _roots.bind(_Cell(value_1))
                                    finally:
                                        _roots.heap.poll()
                                    value_3 = _roots.keep(local_t2p_l46051_d2e520ac73_1)
                                    value_4 = _roots.keep(value_3)
                                with _roots.heap.scope_context:
                                    try:
                                        value_5 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46052_d8d746aec1_5 = _roots.bind(_Cell(value_5))
                                    finally:
                                        _roots.heap.poll()
                                    value_7 = _roots.keep(local_t2p_l46052_d8d746aec1_5)
                                    value_8 = _roots.keep(value_7)
                                with _roots.heap.scope_context:
                                    try:
                                        value_9 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46053_ffdde54436_9 = _roots.bind(_Cell(value_9))
                                    finally:
                                        _roots.heap.poll()
                                    value_11 = _roots.keep(local_t2p_l46053_ffdde54436_9)
                                    value_12 = _roots.keep(value_11)
                                value_13 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("constructor", False, True, True, False, value_4, value_8, value_12))
                                local_t2p_l46054_5993b0093d_13 = _roots.bind(_Cell(value_13))
                            value_15 = _roots.keep(local_t2p_l46054_5993b0093d_13)
                            value_16 = _roots.keep(value_15)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_18 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46055_a6c813e871_18 = _roots.bind(_Cell(value_18))
                                    finally:
                                        _roots.heap.poll()
                                    value_20 = _roots.keep(local_t2p_l46055_a6c813e871_18)
                                    value_21 = _roots.keep(value_20)
                                with _roots.heap.scope_context:
                                    try:
                                        value_22 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("get", 0.0, "get() {\n      return this.atime = dateFromMs(this.atimeMs);\n    }", False)
                                        local_t2p_l46056_36487a5000_22 = _roots.bind(_Cell(value_22))
                                    finally:
                                        _roots.heap.poll()
                                    value_24 = _roots.keep(local_t2p_l46056_36487a5000_22)
                                    value_25 = _roots.keep(value_24)
                                with _roots.heap.scope_context:
                                    try:
                                        value_26 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("set", 1.0, "set(value) {\n      ObjectDefineProperty(this, 'atime', { __proto__: null, value, writable: true });\n    }", False)
                                        local_t2p_l46057_c2e5492de8_26 = _roots.bind(_Cell(value_26))
                                    finally:
                                        _roots.heap.poll()
                                    value_28 = _roots.keep(local_t2p_l46057_c2e5492de8_26)
                                    value_29 = _roots.keep(value_28)
                                value_30 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("atime", True, True, False, True, value_21, value_25, value_29))
                                local_t2p_l46058_55c9074b1c_30 = _roots.bind(_Cell(value_30))
                            value_32 = _roots.keep(local_t2p_l46058_55c9074b1c_30)
                            value_33 = _roots.keep(value_32)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46059_e4848ce939_35 = _roots.bind(_Cell(value_35))
                                    finally:
                                        _roots.heap.poll()
                                    value_37 = _roots.keep(local_t2p_l46059_e4848ce939_35)
                                    value_38 = _roots.keep(value_37)
                                with _roots.heap.scope_context:
                                    try:
                                        value_39 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("get", 0.0, "get() {\n      return this.mtime = dateFromMs(this.mtimeMs);\n    }", False)
                                        local_t2p_l46060_da2b7a6151_39 = _roots.bind(_Cell(value_39))
                                    finally:
                                        _roots.heap.poll()
                                    value_41 = _roots.keep(local_t2p_l46060_da2b7a6151_39)
                                    value_42 = _roots.keep(value_41)
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("set", 1.0, "set(value) {\n      ObjectDefineProperty(this, 'mtime', { __proto__: null, value, writable: true });\n    }", False)
                                        local_t2p_l46061_4b2cbab901_43 = _roots.bind(_Cell(value_43))
                                    finally:
                                        _roots.heap.poll()
                                    value_45 = _roots.keep(local_t2p_l46061_4b2cbab901_43)
                                    value_46 = _roots.keep(value_45)
                                value_47 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("mtime", True, True, False, True, value_38, value_42, value_46))
                                local_t2p_l46062_ba891b5c58_47 = _roots.bind(_Cell(value_47))
                            value_49 = _roots.keep(local_t2p_l46062_ba891b5c58_47)
                            value_50 = _roots.keep(value_49)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_52 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46063_dd078caf1d_52 = _roots.bind(_Cell(value_52))
                                    finally:
                                        _roots.heap.poll()
                                    value_54 = _roots.keep(local_t2p_l46063_dd078caf1d_52)
                                    value_55 = _roots.keep(value_54)
                                with _roots.heap.scope_context:
                                    try:
                                        value_56 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("get", 0.0, "get() {\n      return this.ctime = dateFromMs(this.ctimeMs);\n    }", False)
                                        local_t2p_l46064_6b7e538ab4_56 = _roots.bind(_Cell(value_56))
                                    finally:
                                        _roots.heap.poll()
                                    value_58 = _roots.keep(local_t2p_l46064_6b7e538ab4_56)
                                    value_59 = _roots.keep(value_58)
                                with _roots.heap.scope_context:
                                    try:
                                        value_60 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("set", 1.0, "set(value) {\n      ObjectDefineProperty(this, 'ctime', { __proto__: null, value, writable: true });\n    }", False)
                                        local_t2p_l46065_eae646dccf_60 = _roots.bind(_Cell(value_60))
                                    finally:
                                        _roots.heap.poll()
                                    value_62 = _roots.keep(local_t2p_l46065_eae646dccf_60)
                                    value_63 = _roots.keep(value_62)
                                value_64 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("ctime", True, True, False, True, value_55, value_59, value_63))
                                local_t2p_l46066_3bf606ade4_64 = _roots.bind(_Cell(value_64))
                            value_66 = _roots.keep(local_t2p_l46066_3bf606ade4_64)
                            value_67 = _roots.keep(value_66)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_69 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46067_be83d5a71f_69 = _roots.bind(_Cell(value_69))
                                    finally:
                                        _roots.heap.poll()
                                    value_71 = _roots.keep(local_t2p_l46067_be83d5a71f_69)
                                    value_72 = _roots.keep(value_71)
                                with _roots.heap.scope_context:
                                    try:
                                        value_73 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("get", 0.0, "get() {\n      return this.birthtime = dateFromMs(this.birthtimeMs);\n    }", False)
                                        local_t2p_l46068_81889cfc75_73 = _roots.bind(_Cell(value_73))
                                    finally:
                                        _roots.heap.poll()
                                    value_75 = _roots.keep(local_t2p_l46068_81889cfc75_73)
                                    value_76 = _roots.keep(value_75)
                                with _roots.heap.scope_context:
                                    try:
                                        value_77 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("set", 1.0, "set(value) {\n      ObjectDefineProperty(this, 'birthtime', { __proto__: null, value, writable: true });\n    }", False)
                                        local_t2p_l46069_c147aeec4f_77 = _roots.bind(_Cell(value_77))
                                    finally:
                                        _roots.heap.poll()
                                    value_79 = _roots.keep(local_t2p_l46069_c147aeec4f_77)
                                    value_80 = _roots.keep(value_79)
                                value_81 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("birthtime", True, True, False, True, value_72, value_76, value_80))
                                local_t2p_l46070_37ef21f566_81 = _roots.bind(_Cell(value_81))
                            value_83 = _roots.keep(local_t2p_l46070_37ef21f566_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 1.0, "function(property) {\n  if (isWindows && (property === S_IFIFO || property === S_IFBLK ||\n    property === S_IFSOCK)) {\n    return false;  // Some types are not available on Windows\n  }\n  return (this.mode & S_IFMT) === property;\n}", True)
                                        local_t2p_l46071_0dfab85da1_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        _roots.heap.poll()
                                    value_88 = _roots.keep(local_t2p_l46071_0dfab85da1_86)
                                    value_89 = _roots.keep(value_88)
                                with _roots.heap.scope_context:
                                    try:
                                        value_90 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46072_13909eb420_90 = _roots.bind(_Cell(value_90))
                                    finally:
                                        _roots.heap.poll()
                                    value_92 = _roots.keep(local_t2p_l46072_13909eb420_90)
                                    value_93 = _roots.keep(value_92)
                                with _roots.heap.scope_context:
                                    try:
                                        value_94 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46073_f3b41a4a6d_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        _roots.heap.poll()
                                    value_96 = _roots.keep(local_t2p_l46073_f3b41a4a6d_94)
                                    value_97 = _roots.keep(value_96)
                                value_98 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("_checkModeProperty", True, True, True, False, value_89, value_93, value_97))
                                local_t2p_l46074_e96323613b_98 = _roots.bind(_Cell(value_98))
                            value_100 = _roots.keep(local_t2p_l46074_e96323613b_98)
                            value_101 = _roots.keep(value_100)
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        value_103 = _roots.keep(_Vector([value_17, value_34, value_51, value_68, value_85, value_102], 6))
                        local_t2p_l46075_a4a0444068_103 = _roots.bind(_Cell(value_103))
                    value_105 = _roots.keep(local_t2p_l46075_a4a0444068_103)
                    value_106 = _roots.keep(value_105)
                _roots.operands[0].append(value_106)
                return value_106
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_nodeSta_bc83ae8bd7(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_nodeSta_bc83ae8bd7"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("StatsBase", 10.0, "function StatsBase(dev, mode, nlink, uid, gid, rdev, blksize,\n                   ino, size, blocks) {\n  this.dev = dev;\n  this.mode = mode;\n  this.nlink = nlink;\n  this.uid = uid;\n  this.gid = gid;\n  this.rdev = rdev;\n  this.blksize = blksize;\n  this.ino = ino;\n  this.size = size;\n  this.blocks = blocks;\n}", True)
                                        local_t2p_l46076_6e8a63a77a_1 = _roots.bind(_Cell(value_1))
                                    finally:
                                        _roots.heap.poll()
                                    value_3 = _roots.keep(local_t2p_l46076_6e8a63a77a_1)
                                    value_4 = _roots.keep(value_3)
                                with _roots.heap.scope_context:
                                    try:
                                        value_5 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46077_a919b85598_5 = _roots.bind(_Cell(value_5))
                                    finally:
                                        _roots.heap.poll()
                                    value_7 = _roots.keep(local_t2p_l46077_a919b85598_5)
                                    value_8 = _roots.keep(value_7)
                                with _roots.heap.scope_context:
                                    try:
                                        value_9 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46078_a447c47f8c_9 = _roots.bind(_Cell(value_9))
                                    finally:
                                        _roots.heap.poll()
                                    value_11 = _roots.keep(local_t2p_l46078_a447c47f8c_9)
                                    value_12 = _roots.keep(value_11)
                                value_13 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("constructor", False, True, True, False, value_4, value_8, value_12))
                                local_t2p_l46079_9cbc44dcb1_13 = _roots.bind(_Cell(value_13))
                            value_15 = _roots.keep(local_t2p_l46079_9cbc44dcb1_13)
                            value_16 = _roots.keep(value_15)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_18 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFDIR);\n}", True)
                                        local_t2p_l46080_56a5fa161d_18 = _roots.bind(_Cell(value_18))
                                    finally:
                                        _roots.heap.poll()
                                    value_20 = _roots.keep(local_t2p_l46080_56a5fa161d_18)
                                    value_21 = _roots.keep(value_20)
                                with _roots.heap.scope_context:
                                    try:
                                        value_22 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46081_e23b0b1397_22 = _roots.bind(_Cell(value_22))
                                    finally:
                                        _roots.heap.poll()
                                    value_24 = _roots.keep(local_t2p_l46081_e23b0b1397_22)
                                    value_25 = _roots.keep(value_24)
                                with _roots.heap.scope_context:
                                    try:
                                        value_26 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46082_ad510c72c8_26 = _roots.bind(_Cell(value_26))
                                    finally:
                                        _roots.heap.poll()
                                    value_28 = _roots.keep(local_t2p_l46082_ad510c72c8_26)
                                    value_29 = _roots.keep(value_28)
                                value_30 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isDirectory", True, True, True, False, value_21, value_25, value_29))
                                local_t2p_l46083_69130bb25e_30 = _roots.bind(_Cell(value_30))
                            value_32 = _roots.keep(local_t2p_l46083_69130bb25e_30)
                            value_33 = _roots.keep(value_32)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFREG);\n}", True)
                                        local_t2p_l46084_d6f789efce_35 = _roots.bind(_Cell(value_35))
                                    finally:
                                        _roots.heap.poll()
                                    value_37 = _roots.keep(local_t2p_l46084_d6f789efce_35)
                                    value_38 = _roots.keep(value_37)
                                with _roots.heap.scope_context:
                                    try:
                                        value_39 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46085_5691929e9a_39 = _roots.bind(_Cell(value_39))
                                    finally:
                                        _roots.heap.poll()
                                    value_41 = _roots.keep(local_t2p_l46085_5691929e9a_39)
                                    value_42 = _roots.keep(value_41)
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46086_907439af4a_43 = _roots.bind(_Cell(value_43))
                                    finally:
                                        _roots.heap.poll()
                                    value_45 = _roots.keep(local_t2p_l46086_907439af4a_43)
                                    value_46 = _roots.keep(value_45)
                                value_47 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isFile", True, True, True, False, value_38, value_42, value_46))
                                local_t2p_l46087_9d12b8c770_47 = _roots.bind(_Cell(value_47))
                            value_49 = _roots.keep(local_t2p_l46087_9d12b8c770_47)
                            value_50 = _roots.keep(value_49)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_52 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFBLK);\n}", True)
                                        local_t2p_l46088_900bff6cd9_52 = _roots.bind(_Cell(value_52))
                                    finally:
                                        _roots.heap.poll()
                                    value_54 = _roots.keep(local_t2p_l46088_900bff6cd9_52)
                                    value_55 = _roots.keep(value_54)
                                with _roots.heap.scope_context:
                                    try:
                                        value_56 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46089_c6d6ea9443_56 = _roots.bind(_Cell(value_56))
                                    finally:
                                        _roots.heap.poll()
                                    value_58 = _roots.keep(local_t2p_l46089_c6d6ea9443_56)
                                    value_59 = _roots.keep(value_58)
                                with _roots.heap.scope_context:
                                    try:
                                        value_60 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46090_2e9e79375c_60 = _roots.bind(_Cell(value_60))
                                    finally:
                                        _roots.heap.poll()
                                    value_62 = _roots.keep(local_t2p_l46090_2e9e79375c_60)
                                    value_63 = _roots.keep(value_62)
                                value_64 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isBlockDevice", True, True, True, False, value_55, value_59, value_63))
                                local_t2p_l46091_ae529fc754_64 = _roots.bind(_Cell(value_64))
                            value_66 = _roots.keep(local_t2p_l46091_ae529fc754_64)
                            value_67 = _roots.keep(value_66)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_69 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFCHR);\n}", True)
                                        local_t2p_l46092_3f8543adba_69 = _roots.bind(_Cell(value_69))
                                    finally:
                                        _roots.heap.poll()
                                    value_71 = _roots.keep(local_t2p_l46092_3f8543adba_69)
                                    value_72 = _roots.keep(value_71)
                                with _roots.heap.scope_context:
                                    try:
                                        value_73 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46093_e254156af2_73 = _roots.bind(_Cell(value_73))
                                    finally:
                                        _roots.heap.poll()
                                    value_75 = _roots.keep(local_t2p_l46093_e254156af2_73)
                                    value_76 = _roots.keep(value_75)
                                with _roots.heap.scope_context:
                                    try:
                                        value_77 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46094_967de76111_77 = _roots.bind(_Cell(value_77))
                                    finally:
                                        _roots.heap.poll()
                                    value_79 = _roots.keep(local_t2p_l46094_967de76111_77)
                                    value_80 = _roots.keep(value_79)
                                value_81 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isCharacterDevice", True, True, True, False, value_72, value_76, value_80))
                                local_t2p_l46095_6bfe3e5d03_81 = _roots.bind(_Cell(value_81))
                            value_83 = _roots.keep(local_t2p_l46095_6bfe3e5d03_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFLNK);\n}", True)
                                        local_t2p_l46096_26c5a1ac8f_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        _roots.heap.poll()
                                    value_88 = _roots.keep(local_t2p_l46096_26c5a1ac8f_86)
                                    value_89 = _roots.keep(value_88)
                                with _roots.heap.scope_context:
                                    try:
                                        value_90 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46097_215507d486_90 = _roots.bind(_Cell(value_90))
                                    finally:
                                        _roots.heap.poll()
                                    value_92 = _roots.keep(local_t2p_l46097_215507d486_90)
                                    value_93 = _roots.keep(value_92)
                                with _roots.heap.scope_context:
                                    try:
                                        value_94 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46098_a113407de7_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        _roots.heap.poll()
                                    value_96 = _roots.keep(local_t2p_l46098_a113407de7_94)
                                    value_97 = _roots.keep(value_96)
                                value_98 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isSymbolicLink", True, True, True, False, value_89, value_93, value_97))
                                local_t2p_l46099_d5a34c7fb4_98 = _roots.bind(_Cell(value_98))
                            value_100 = _roots.keep(local_t2p_l46099_d5a34c7fb4_98)
                            value_101 = _roots.keep(value_100)
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_103 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFIFO);\n}", True)
                                        local_t2p_l46100_bf3a71fbd0_103 = _roots.bind(_Cell(value_103))
                                    finally:
                                        _roots.heap.poll()
                                    value_105 = _roots.keep(local_t2p_l46100_bf3a71fbd0_103)
                                    value_106 = _roots.keep(value_105)
                                with _roots.heap.scope_context:
                                    try:
                                        value_107 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46101_e0418262f8_107 = _roots.bind(_Cell(value_107))
                                    finally:
                                        _roots.heap.poll()
                                    value_109 = _roots.keep(local_t2p_l46101_e0418262f8_107)
                                    value_110 = _roots.keep(value_109)
                                with _roots.heap.scope_context:
                                    try:
                                        value_111 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46102_613162c1b1_111 = _roots.bind(_Cell(value_111))
                                    finally:
                                        _roots.heap.poll()
                                    value_113 = _roots.keep(local_t2p_l46102_613162c1b1_111)
                                    value_114 = _roots.keep(value_113)
                                value_115 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isFIFO", True, True, True, False, value_106, value_110, value_114))
                                local_t2p_l46103_eee37c45e0_115 = _roots.bind(_Cell(value_115))
                            value_117 = _roots.keep(local_t2p_l46103_eee37c45e0_115)
                            value_118 = _roots.keep(value_117)
                        value_119 = _Cell(value_118)
                        _roots.operands[-1].append(value_119)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_120 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFSOCK);\n}", True)
                                        local_t2p_l46104_14232b7e8d_120 = _roots.bind(_Cell(value_120))
                                    finally:
                                        _roots.heap.poll()
                                    value_122 = _roots.keep(local_t2p_l46104_14232b7e8d_120)
                                    value_123 = _roots.keep(value_122)
                                with _roots.heap.scope_context:
                                    try:
                                        value_124 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46105_25129c46dd_124 = _roots.bind(_Cell(value_124))
                                    finally:
                                        _roots.heap.poll()
                                    value_126 = _roots.keep(local_t2p_l46105_25129c46dd_124)
                                    value_127 = _roots.keep(value_126)
                                with _roots.heap.scope_context:
                                    try:
                                        value_128 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46106_bb6b28abb6_128 = _roots.bind(_Cell(value_128))
                                    finally:
                                        _roots.heap.poll()
                                    value_130 = _roots.keep(local_t2p_l46106_bb6b28abb6_128)
                                    value_131 = _roots.keep(value_130)
                                value_132 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isSocket", True, True, True, False, value_123, value_127, value_131))
                                local_t2p_l46107_9a79c116d7_132 = _roots.bind(_Cell(value_132))
                            value_134 = _roots.keep(local_t2p_l46107_9a79c116d7_132)
                            value_135 = _roots.keep(value_134)
                        value_136 = _Cell(value_135)
                        _roots.operands[-1].append(value_136)
                        value_137 = _roots.keep(_Vector([value_17, value_34, value_51, value_68, value_85, value_102, value_119, value_136], 8))
                        local_t2p_l46108_88b774419c_137 = _roots.bind(_Cell(value_137))
                    value_139 = _roots.keep(local_t2p_l46108_88b774419c_137)
                    value_140 = _roots.keep(value_139)
                _roots.operands[0].append(value_140)
                return value_140
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_nodeSta_078a29625f(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_nodeSta_078a29625f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46109_7aeb2b2fff_1 = _roots.bind(_Cell(value_1))
                                    finally:
                                        _roots.heap.poll()
                                    value_3 = _roots.keep(local_t2p_l46109_7aeb2b2fff_1)
                                    value_4 = _roots.keep(value_3)
                                with _roots.heap.scope_context:
                                    try:
                                        value_5 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46110_65d38da6aa_5 = _roots.bind(_Cell(value_5))
                                    finally:
                                        _roots.heap.poll()
                                    value_7 = _roots.keep(local_t2p_l46110_65d38da6aa_5)
                                    value_8 = _roots.keep(value_7)
                                with _roots.heap.scope_context:
                                    try:
                                        value_9 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46111_0b7b5963fa_9 = _roots.bind(_Cell(value_9))
                                    finally:
                                        _roots.heap.poll()
                                    value_11 = _roots.keep(local_t2p_l46111_0b7b5963fa_9)
                                    value_12 = _roots.keep(value_11)
                                value_13 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("dev", True, True, True, False, value_4, value_8, value_12))
                                local_t2p_l46112_6dc5906773_13 = _roots.bind(_Cell(value_13))
                            value_15 = _roots.keep(local_t2p_l46112_6dc5906773_13)
                            value_16 = _roots.keep(value_15)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_18 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46113_c77cd4cfa4_18 = _roots.bind(_Cell(value_18))
                                    finally:
                                        _roots.heap.poll()
                                    value_20 = _roots.keep(local_t2p_l46113_c77cd4cfa4_18)
                                    value_21 = _roots.keep(value_20)
                                with _roots.heap.scope_context:
                                    try:
                                        value_22 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46114_00591d2bda_22 = _roots.bind(_Cell(value_22))
                                    finally:
                                        _roots.heap.poll()
                                    value_24 = _roots.keep(local_t2p_l46114_00591d2bda_22)
                                    value_25 = _roots.keep(value_24)
                                with _roots.heap.scope_context:
                                    try:
                                        value_26 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46115_22bbe5a39d_26 = _roots.bind(_Cell(value_26))
                                    finally:
                                        _roots.heap.poll()
                                    value_28 = _roots.keep(local_t2p_l46115_22bbe5a39d_26)
                                    value_29 = _roots.keep(value_28)
                                value_30 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("mode", True, True, True, False, value_21, value_25, value_29))
                                local_t2p_l46116_3e9a8f6580_30 = _roots.bind(_Cell(value_30))
                            value_32 = _roots.keep(local_t2p_l46116_3e9a8f6580_30)
                            value_33 = _roots.keep(value_32)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46117_57cd2bb2b4_35 = _roots.bind(_Cell(value_35))
                                    finally:
                                        _roots.heap.poll()
                                    value_37 = _roots.keep(local_t2p_l46117_57cd2bb2b4_35)
                                    value_38 = _roots.keep(value_37)
                                with _roots.heap.scope_context:
                                    try:
                                        value_39 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46118_be15c474b8_39 = _roots.bind(_Cell(value_39))
                                    finally:
                                        _roots.heap.poll()
                                    value_41 = _roots.keep(local_t2p_l46118_be15c474b8_39)
                                    value_42 = _roots.keep(value_41)
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46119_aad8b47669_43 = _roots.bind(_Cell(value_43))
                                    finally:
                                        _roots.heap.poll()
                                    value_45 = _roots.keep(local_t2p_l46119_aad8b47669_43)
                                    value_46 = _roots.keep(value_45)
                                value_47 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("nlink", True, True, True, False, value_38, value_42, value_46))
                                local_t2p_l46120_8f5f7ce73b_47 = _roots.bind(_Cell(value_47))
                            value_49 = _roots.keep(local_t2p_l46120_8f5f7ce73b_47)
                            value_50 = _roots.keep(value_49)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_52 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46121_b902b769dd_52 = _roots.bind(_Cell(value_52))
                                    finally:
                                        _roots.heap.poll()
                                    value_54 = _roots.keep(local_t2p_l46121_b902b769dd_52)
                                    value_55 = _roots.keep(value_54)
                                with _roots.heap.scope_context:
                                    try:
                                        value_56 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46122_5eda3d128f_56 = _roots.bind(_Cell(value_56))
                                    finally:
                                        _roots.heap.poll()
                                    value_58 = _roots.keep(local_t2p_l46122_5eda3d128f_56)
                                    value_59 = _roots.keep(value_58)
                                with _roots.heap.scope_context:
                                    try:
                                        value_60 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46123_d145daed8b_60 = _roots.bind(_Cell(value_60))
                                    finally:
                                        _roots.heap.poll()
                                    value_62 = _roots.keep(local_t2p_l46123_d145daed8b_60)
                                    value_63 = _roots.keep(value_62)
                                value_64 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("uid", True, True, True, False, value_55, value_59, value_63))
                                local_t2p_l46124_708eb75ca9_64 = _roots.bind(_Cell(value_64))
                            value_66 = _roots.keep(local_t2p_l46124_708eb75ca9_64)
                            value_67 = _roots.keep(value_66)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_69 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46125_5da2126c49_69 = _roots.bind(_Cell(value_69))
                                    finally:
                                        _roots.heap.poll()
                                    value_71 = _roots.keep(local_t2p_l46125_5da2126c49_69)
                                    value_72 = _roots.keep(value_71)
                                with _roots.heap.scope_context:
                                    try:
                                        value_73 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46126_bf4d709670_73 = _roots.bind(_Cell(value_73))
                                    finally:
                                        _roots.heap.poll()
                                    value_75 = _roots.keep(local_t2p_l46126_bf4d709670_73)
                                    value_76 = _roots.keep(value_75)
                                with _roots.heap.scope_context:
                                    try:
                                        value_77 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46127_fa17c6707f_77 = _roots.bind(_Cell(value_77))
                                    finally:
                                        _roots.heap.poll()
                                    value_79 = _roots.keep(local_t2p_l46127_fa17c6707f_77)
                                    value_80 = _roots.keep(value_79)
                                value_81 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("gid", True, True, True, False, value_72, value_76, value_80))
                                local_t2p_l46128_c9b884b46a_81 = _roots.bind(_Cell(value_81))
                            value_83 = _roots.keep(local_t2p_l46128_c9b884b46a_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46129_a1070b1f7c_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        _roots.heap.poll()
                                    value_88 = _roots.keep(local_t2p_l46129_a1070b1f7c_86)
                                    value_89 = _roots.keep(value_88)
                                with _roots.heap.scope_context:
                                    try:
                                        value_90 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46130_727499fabb_90 = _roots.bind(_Cell(value_90))
                                    finally:
                                        _roots.heap.poll()
                                    value_92 = _roots.keep(local_t2p_l46130_727499fabb_90)
                                    value_93 = _roots.keep(value_92)
                                with _roots.heap.scope_context:
                                    try:
                                        value_94 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46131_0ff38f45be_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        _roots.heap.poll()
                                    value_96 = _roots.keep(local_t2p_l46131_0ff38f45be_94)
                                    value_97 = _roots.keep(value_96)
                                value_98 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("rdev", True, True, True, False, value_89, value_93, value_97))
                                local_t2p_l46132_c54082742b_98 = _roots.bind(_Cell(value_98))
                            value_100 = _roots.keep(local_t2p_l46132_c54082742b_98)
                            value_101 = _roots.keep(value_100)
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_103 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46133_f495c77332_103 = _roots.bind(_Cell(value_103))
                                    finally:
                                        _roots.heap.poll()
                                    value_105 = _roots.keep(local_t2p_l46133_f495c77332_103)
                                    value_106 = _roots.keep(value_105)
                                with _roots.heap.scope_context:
                                    try:
                                        value_107 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46134_71d9ff8b1b_107 = _roots.bind(_Cell(value_107))
                                    finally:
                                        _roots.heap.poll()
                                    value_109 = _roots.keep(local_t2p_l46134_71d9ff8b1b_107)
                                    value_110 = _roots.keep(value_109)
                                with _roots.heap.scope_context:
                                    try:
                                        value_111 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46135_9946298bab_111 = _roots.bind(_Cell(value_111))
                                    finally:
                                        _roots.heap.poll()
                                    value_113 = _roots.keep(local_t2p_l46135_9946298bab_111)
                                    value_114 = _roots.keep(value_113)
                                value_115 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("blksize", True, True, True, False, value_106, value_110, value_114))
                                local_t2p_l46136_8f090b4607_115 = _roots.bind(_Cell(value_115))
                            value_117 = _roots.keep(local_t2p_l46136_8f090b4607_115)
                            value_118 = _roots.keep(value_117)
                        value_119 = _Cell(value_118)
                        _roots.operands[-1].append(value_119)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_120 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46137_152551c562_120 = _roots.bind(_Cell(value_120))
                                    finally:
                                        _roots.heap.poll()
                                    value_122 = _roots.keep(local_t2p_l46137_152551c562_120)
                                    value_123 = _roots.keep(value_122)
                                with _roots.heap.scope_context:
                                    try:
                                        value_124 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46138_b2621ba5fd_124 = _roots.bind(_Cell(value_124))
                                    finally:
                                        _roots.heap.poll()
                                    value_126 = _roots.keep(local_t2p_l46138_b2621ba5fd_124)
                                    value_127 = _roots.keep(value_126)
                                with _roots.heap.scope_context:
                                    try:
                                        value_128 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46139_03ca08dab1_128 = _roots.bind(_Cell(value_128))
                                    finally:
                                        _roots.heap.poll()
                                    value_130 = _roots.keep(local_t2p_l46139_03ca08dab1_128)
                                    value_131 = _roots.keep(value_130)
                                value_132 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("ino", True, True, True, False, value_123, value_127, value_131))
                                local_t2p_l46140_bac85866f1_132 = _roots.bind(_Cell(value_132))
                            value_134 = _roots.keep(local_t2p_l46140_bac85866f1_132)
                            value_135 = _roots.keep(value_134)
                        value_136 = _Cell(value_135)
                        _roots.operands[-1].append(value_136)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_137 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46141_ca2f6f58b6_137 = _roots.bind(_Cell(value_137))
                                    finally:
                                        _roots.heap.poll()
                                    value_139 = _roots.keep(local_t2p_l46141_ca2f6f58b6_137)
                                    value_140 = _roots.keep(value_139)
                                with _roots.heap.scope_context:
                                    try:
                                        value_141 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46142_e0a1bfcdcb_141 = _roots.bind(_Cell(value_141))
                                    finally:
                                        _roots.heap.poll()
                                    value_143 = _roots.keep(local_t2p_l46142_e0a1bfcdcb_141)
                                    value_144 = _roots.keep(value_143)
                                with _roots.heap.scope_context:
                                    try:
                                        value_145 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46143_40fd24f510_145 = _roots.bind(_Cell(value_145))
                                    finally:
                                        _roots.heap.poll()
                                    value_147 = _roots.keep(local_t2p_l46143_40fd24f510_145)
                                    value_148 = _roots.keep(value_147)
                                value_149 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("size", True, True, True, False, value_140, value_144, value_148))
                                local_t2p_l46144_2c7d41de97_149 = _roots.bind(_Cell(value_149))
                            value_151 = _roots.keep(local_t2p_l46144_2c7d41de97_149)
                            value_152 = _roots.keep(value_151)
                        value_153 = _Cell(value_152)
                        _roots.operands[-1].append(value_153)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_154 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46145_7030f1f4c0_154 = _roots.bind(_Cell(value_154))
                                    finally:
                                        _roots.heap.poll()
                                    value_156 = _roots.keep(local_t2p_l46145_7030f1f4c0_154)
                                    value_157 = _roots.keep(value_156)
                                with _roots.heap.scope_context:
                                    try:
                                        value_158 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46146_6de718160e_158 = _roots.bind(_Cell(value_158))
                                    finally:
                                        _roots.heap.poll()
                                    value_160 = _roots.keep(local_t2p_l46146_6de718160e_158)
                                    value_161 = _roots.keep(value_160)
                                with _roots.heap.scope_context:
                                    try:
                                        value_162 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46147_0c1816083a_162 = _roots.bind(_Cell(value_162))
                                    finally:
                                        _roots.heap.poll()
                                    value_164 = _roots.keep(local_t2p_l46147_0c1816083a_162)
                                    value_165 = _roots.keep(value_164)
                                value_166 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("blocks", True, True, True, False, value_157, value_161, value_165))
                                local_t2p_l46148_cdd96162d4_166 = _roots.bind(_Cell(value_166))
                            value_168 = _roots.keep(local_t2p_l46148_cdd96162d4_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_171 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46149_d1144c90fa_171 = _roots.bind(_Cell(value_171))
                                    finally:
                                        _roots.heap.poll()
                                    value_173 = _roots.keep(local_t2p_l46149_d1144c90fa_171)
                                    value_174 = _roots.keep(value_173)
                                with _roots.heap.scope_context:
                                    try:
                                        value_175 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46150_0e1a1356ac_175 = _roots.bind(_Cell(value_175))
                                    finally:
                                        _roots.heap.poll()
                                    value_177 = _roots.keep(local_t2p_l46150_0e1a1356ac_175)
                                    value_178 = _roots.keep(value_177)
                                with _roots.heap.scope_context:
                                    try:
                                        value_179 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46151_d29d110365_179 = _roots.bind(_Cell(value_179))
                                    finally:
                                        _roots.heap.poll()
                                    value_181 = _roots.keep(local_t2p_l46151_d29d110365_179)
                                    value_182 = _roots.keep(value_181)
                                value_183 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("atimeMs", True, True, True, False, value_174, value_178, value_182))
                                local_t2p_l46152_2108d2b9ee_183 = _roots.bind(_Cell(value_183))
                            value_185 = _roots.keep(local_t2p_l46152_2108d2b9ee_183)
                            value_186 = _roots.keep(value_185)
                        value_187 = _Cell(value_186)
                        _roots.operands[-1].append(value_187)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_188 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46153_16e229e377_188 = _roots.bind(_Cell(value_188))
                                    finally:
                                        _roots.heap.poll()
                                    value_190 = _roots.keep(local_t2p_l46153_16e229e377_188)
                                    value_191 = _roots.keep(value_190)
                                with _roots.heap.scope_context:
                                    try:
                                        value_192 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46154_8a1a3a5311_192 = _roots.bind(_Cell(value_192))
                                    finally:
                                        _roots.heap.poll()
                                    value_194 = _roots.keep(local_t2p_l46154_8a1a3a5311_192)
                                    value_195 = _roots.keep(value_194)
                                with _roots.heap.scope_context:
                                    try:
                                        value_196 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46155_bbf787b5f2_196 = _roots.bind(_Cell(value_196))
                                    finally:
                                        _roots.heap.poll()
                                    value_198 = _roots.keep(local_t2p_l46155_bbf787b5f2_196)
                                    value_199 = _roots.keep(value_198)
                                value_200 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("mtimeMs", True, True, True, False, value_191, value_195, value_199))
                                local_t2p_l46156_d59df54b95_200 = _roots.bind(_Cell(value_200))
                            value_202 = _roots.keep(local_t2p_l46156_d59df54b95_200)
                            value_203 = _roots.keep(value_202)
                        value_204 = _Cell(value_203)
                        _roots.operands[-1].append(value_204)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_205 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46157_3e3314d235_205 = _roots.bind(_Cell(value_205))
                                    finally:
                                        _roots.heap.poll()
                                    value_207 = _roots.keep(local_t2p_l46157_3e3314d235_205)
                                    value_208 = _roots.keep(value_207)
                                with _roots.heap.scope_context:
                                    try:
                                        value_209 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46158_31e4bfa8fe_209 = _roots.bind(_Cell(value_209))
                                    finally:
                                        _roots.heap.poll()
                                    value_211 = _roots.keep(local_t2p_l46158_31e4bfa8fe_209)
                                    value_212 = _roots.keep(value_211)
                                with _roots.heap.scope_context:
                                    try:
                                        value_213 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46159_097c6ac632_213 = _roots.bind(_Cell(value_213))
                                    finally:
                                        _roots.heap.poll()
                                    value_215 = _roots.keep(local_t2p_l46159_097c6ac632_213)
                                    value_216 = _roots.keep(value_215)
                                value_217 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("ctimeMs", True, True, True, False, value_208, value_212, value_216))
                                local_t2p_l46160_06c9d731cd_217 = _roots.bind(_Cell(value_217))
                            value_219 = _roots.keep(local_t2p_l46160_06c9d731cd_217)
                            value_220 = _roots.keep(value_219)
                        value_221 = _Cell(value_220)
                        _roots.operands[-1].append(value_221)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_222 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46161_bc1a2b5677_222 = _roots.bind(_Cell(value_222))
                                    finally:
                                        _roots.heap.poll()
                                    value_224 = _roots.keep(local_t2p_l46161_bc1a2b5677_222)
                                    value_225 = _roots.keep(value_224)
                                with _roots.heap.scope_context:
                                    try:
                                        value_226 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46162_e816cc63d5_226 = _roots.bind(_Cell(value_226))
                                    finally:
                                        _roots.heap.poll()
                                    value_228 = _roots.keep(local_t2p_l46162_e816cc63d5_226)
                                    value_229 = _roots.keep(value_228)
                                with _roots.heap.scope_context:
                                    try:
                                        value_230 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46163_1d3c148cff_230 = _roots.bind(_Cell(value_230))
                                    finally:
                                        _roots.heap.poll()
                                    value_232 = _roots.keep(local_t2p_l46163_1d3c148cff_230)
                                    value_233 = _roots.keep(value_232)
                                value_234 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("birthtimeMs", True, True, True, False, value_225, value_229, value_233))
                                local_t2p_l46164_29008c9725_234 = _roots.bind(_Cell(value_234))
                            value_236 = _roots.keep(local_t2p_l46164_29008c9725_234)
                            value_237 = _roots.keep(value_236)
                        value_238 = _Cell(value_237)
                        _roots.operands[-1].append(value_238)
                        value_239 = _roots.keep(_Vector([value_17, value_34, value_51, value_68, value_85, value_102, value_119, value_136, value_153, value_170, value_187, value_204, value_221, value_238], 14))
                        local_t2p_l46165_cc45ebf6e7_239 = _roots.bind(_Cell(value_239))
                    value_241 = _roots.keep(local_t2p_l46165_cc45ebf6e7_239)
                    value_242 = _roots.keep(value_241)
                _roots.operands[0].append(value_242)
                return value_242
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_nodeLst_0984a72820(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_nodeLst_0984a72820"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("lstatSync", 1.0, "function lstatSync(path, options = { bigint: false, throwIfNoEntry: true }) {\n  path = getValidatedPath(path);\n  if (permission.isEnabled() && !permission.has('fs.read', path)) {\n    const resource = BufferIsBuffer(path) ? BufferToString(path) : path;\n    throw new ERR_ACCESS_DENIED('Access to this API has been restricted', 'FileSystemRead', resource);\n  }\n  const stats = binding.lstat(\n    path,\n    options.bigint,\n    undefined,\n    options.throwIfNoEntry,\n  );\n\n  if (stats === undefined) {\n    return;\n  }\n  return getStatsFromBinding(stats);\n}", True)
                        local_t2p_l46166_d3cbfa2fb2_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46166_d3cbfa2fb2_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_nodeRea_e17520454a(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_nodeRea_e17520454a"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("realpathSync", 2.0, "function realpathSync(p, options) {\n  options = getOptions(options);\n  p = toPathIfFileURL(p);\n  if (typeof p !== 'string') {\n    p += '';\n  }\n  validatePath(p);\n  p = pathModule.resolve(p);\n\n  const cache = options[realpathCacheKey];\n  const maybeCachedResult = cache?.get(p);\n  if (maybeCachedResult) {\n    return maybeCachedResult;\n  }\n\n  const seenLinks = new SafeMap();\n  const knownHard = new SafeSet();\n  const original = p;\n\n  // Current character position in p\n  let pos;\n  // The partial path so far, including a trailing slash if any\n  let current;\n  // The partial path without a trailing slash (except when pointing at a root)\n  let base;\n  // The partial path scanned in the previous round, with slash\n  let previous;\n\n  // Skip over roots\n  current = base = splitRoot(p);\n  pos = current.length;\n\n  // On windows, check that the root exists. On unix there is no need.\n  if (isWindows) {\n    const out = binding.lstat(base, false, undefined, true /* throwIfNoEntry */);\n    if (out === undefined) {\n      return;\n    }\n    knownHard.add(base);\n  }\n\n  // Walk down the path, swapping out linked path parts for their real\n  // values\n  // NB: p.length changes.\n  while (pos < p.length) {\n    // find the next part\n    const result = nextPart(p, pos);\n    previous = current;\n    if (result === -1) {\n      const last = StringPrototypeSlice(p, pos);\n      current += last;\n      base = previous + last;\n      pos = p.length;\n    } else {\n      current += StringPrototypeSlice(p, pos, result + 1);\n      base = previous + StringPrototypeSlice(p, pos, result);\n      pos = result + 1;\n    }\n\n    // Continue if not a symlink, break if a pipe/socket\n    if (knownHard.has(base) || cache?.get(base) === base) {\n      if (isFileType(statValues, S_IFIFO) ||\n          isFileType(statValues, S_IFSOCK)) {\n        break;\n      }\n      continue;\n    }\n\n    let resolvedLink;\n    const maybeCachedResolved = cache?.get(base);\n    if (maybeCachedResolved) {\n      resolvedLink = maybeCachedResolved;\n    } else {\n      // Use stats array directly to avoid creating an fs.Stats instance just\n      // for our internal use.\n\n      const stats = binding.lstat(base, true, undefined, true /* throwIfNoEntry */);\n      if (stats === undefined) {\n        return;\n      }\n\n      if (!isFileType(stats, S_IFLNK)) {\n        knownHard.add(base);\n        cache?.set(base, base);\n        continue;\n      }\n\n      // Read the link if it wasn't read before\n      // dev/ino always return 0 on windows, so skip the check.\n      let linkTarget = null;\n      let id;\n      if (!isWindows) {\n        const dev = BigIntPrototypeToString(stats[0], 32);\n        const ino = BigIntPrototypeToString(stats[7], 32);\n        id = `${dev}:${ino}`;\n        if (seenLinks.has(id)) {\n          linkTarget = seenLinks.get(id);\n        }\n      }\n      if (linkTarget === null) {\n        binding.stat(base, false, undefined, true);\n        linkTarget = binding.readlink(base, undefined);\n      }\n      resolvedLink = pathModule.resolve(previous, linkTarget);\n\n      cache?.set(base, resolvedLink);\n      if (!isWindows) seenLinks.set(id, linkTarget);\n    }\n\n    // Resolve the link, then start over\n    p = pathModule.resolve(resolvedLink, StringPrototypeSlice(p, pos));\n\n    // Skip over roots\n    current = base = splitRoot(p);\n    pos = current.length;\n\n    // On windows, check that the root exists. On unix there is no need.\n    if (isWindows && !knownHard.has(base)) {\n      const out = binding.lstat(base, false, undefined, true /* throwIfNoEntry */);\n      if (out === undefined) {\n        return;\n      }\n      knownHard.add(base);\n    }\n  }\n\n  cache?.set(original, p);\n  return encodeRealpathResult(p, options);\n}", True)
                        local_t2p_l46167_df18216369_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46167_df18216369_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_electro_10a8d52566(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_electro_10a8d52566"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("Stats", 14.0, "function Stats(dev, mode, nlink, uid, gid, rdev, blksize,\n               ino, size, blocks,\n               atimeMs, mtimeMs, ctimeMs, birthtimeMs) {\n  FunctionPrototypeCall(StatsBase, this, dev, mode, nlink, uid, gid, rdev,\n                        blksize, ino, size, blocks);\n  this.atimeMs = atimeMs;\n  this.mtimeMs = mtimeMs;\n  this.ctimeMs = ctimeMs;\n  this.birthtimeMs = birthtimeMs;\n}", True)
                                        local_t2p_l46168_4363cd876c_1 = _roots.bind(_Cell(value_1))
                                    finally:
                                        _roots.heap.poll()
                                    value_3 = _roots.keep(local_t2p_l46168_4363cd876c_1)
                                    value_4 = _roots.keep(value_3)
                                with _roots.heap.scope_context:
                                    try:
                                        value_5 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46169_9e7339cdd0_5 = _roots.bind(_Cell(value_5))
                                    finally:
                                        _roots.heap.poll()
                                    value_7 = _roots.keep(local_t2p_l46169_9e7339cdd0_5)
                                    value_8 = _roots.keep(value_7)
                                with _roots.heap.scope_context:
                                    try:
                                        value_9 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46170_44fec0fcdb_9 = _roots.bind(_Cell(value_9))
                                    finally:
                                        _roots.heap.poll()
                                    value_11 = _roots.keep(local_t2p_l46170_44fec0fcdb_9)
                                    value_12 = _roots.keep(value_11)
                                value_13 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("constructor", False, True, True, False, value_4, value_8, value_12))
                                local_t2p_l46171_89db0f4a1e_13 = _roots.bind(_Cell(value_13))
                            value_15 = _roots.keep(local_t2p_l46171_89db0f4a1e_13)
                            value_16 = _roots.keep(value_15)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_18 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46172_b6f10c2160_18 = _roots.bind(_Cell(value_18))
                                    finally:
                                        _roots.heap.poll()
                                    value_20 = _roots.keep(local_t2p_l46172_b6f10c2160_18)
                                    value_21 = _roots.keep(value_20)
                                with _roots.heap.scope_context:
                                    try:
                                        value_22 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("get", 0.0, "get() {\n      return setOwnProperty(this, 'atime', dateFromMs(this.atimeMs));\n    }", False)
                                        local_t2p_l46173_52aebe3385_22 = _roots.bind(_Cell(value_22))
                                    finally:
                                        _roots.heap.poll()
                                    value_24 = _roots.keep(local_t2p_l46173_52aebe3385_22)
                                    value_25 = _roots.keep(value_24)
                                with _roots.heap.scope_context:
                                    try:
                                        value_26 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("set", 1.0, "set(value) {\n      setOwnProperty(this, 'atime', value);\n    }", False)
                                        local_t2p_l46174_2056ea4684_26 = _roots.bind(_Cell(value_26))
                                    finally:
                                        _roots.heap.poll()
                                    value_28 = _roots.keep(local_t2p_l46174_2056ea4684_26)
                                    value_29 = _roots.keep(value_28)
                                value_30 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("atime", True, True, False, True, value_21, value_25, value_29))
                                local_t2p_l46175_7c3434daeb_30 = _roots.bind(_Cell(value_30))
                            value_32 = _roots.keep(local_t2p_l46175_7c3434daeb_30)
                            value_33 = _roots.keep(value_32)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46176_5adb55c35d_35 = _roots.bind(_Cell(value_35))
                                    finally:
                                        _roots.heap.poll()
                                    value_37 = _roots.keep(local_t2p_l46176_5adb55c35d_35)
                                    value_38 = _roots.keep(value_37)
                                with _roots.heap.scope_context:
                                    try:
                                        value_39 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("get", 0.0, "get() {\n      return setOwnProperty(this, 'mtime', dateFromMs(this.mtimeMs));\n    }", False)
                                        local_t2p_l46177_727d9b1b21_39 = _roots.bind(_Cell(value_39))
                                    finally:
                                        _roots.heap.poll()
                                    value_41 = _roots.keep(local_t2p_l46177_727d9b1b21_39)
                                    value_42 = _roots.keep(value_41)
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("set", 1.0, "set(value) {\n      setOwnProperty(this, 'mtime', value);\n    }", False)
                                        local_t2p_l46178_909fadd7e7_43 = _roots.bind(_Cell(value_43))
                                    finally:
                                        _roots.heap.poll()
                                    value_45 = _roots.keep(local_t2p_l46178_909fadd7e7_43)
                                    value_46 = _roots.keep(value_45)
                                value_47 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("mtime", True, True, False, True, value_38, value_42, value_46))
                                local_t2p_l46179_12135cefc6_47 = _roots.bind(_Cell(value_47))
                            value_49 = _roots.keep(local_t2p_l46179_12135cefc6_47)
                            value_50 = _roots.keep(value_49)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_52 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46180_27255fb9e2_52 = _roots.bind(_Cell(value_52))
                                    finally:
                                        _roots.heap.poll()
                                    value_54 = _roots.keep(local_t2p_l46180_27255fb9e2_52)
                                    value_55 = _roots.keep(value_54)
                                with _roots.heap.scope_context:
                                    try:
                                        value_56 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("get", 0.0, "get() {\n      return setOwnProperty(this, 'ctime', dateFromMs(this.ctimeMs));\n    }", False)
                                        local_t2p_l46181_0bba572a28_56 = _roots.bind(_Cell(value_56))
                                    finally:
                                        _roots.heap.poll()
                                    value_58 = _roots.keep(local_t2p_l46181_0bba572a28_56)
                                    value_59 = _roots.keep(value_58)
                                with _roots.heap.scope_context:
                                    try:
                                        value_60 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("set", 1.0, "set(value) {\n      setOwnProperty(this, 'ctime', value);\n    }", False)
                                        local_t2p_l46182_ace6aa1ecb_60 = _roots.bind(_Cell(value_60))
                                    finally:
                                        _roots.heap.poll()
                                    value_62 = _roots.keep(local_t2p_l46182_ace6aa1ecb_60)
                                    value_63 = _roots.keep(value_62)
                                value_64 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("ctime", True, True, False, True, value_55, value_59, value_63))
                                local_t2p_l46183_27582a87a0_64 = _roots.bind(_Cell(value_64))
                            value_66 = _roots.keep(local_t2p_l46183_27582a87a0_64)
                            value_67 = _roots.keep(value_66)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_69 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46184_df81279421_69 = _roots.bind(_Cell(value_69))
                                    finally:
                                        _roots.heap.poll()
                                    value_71 = _roots.keep(local_t2p_l46184_df81279421_69)
                                    value_72 = _roots.keep(value_71)
                                with _roots.heap.scope_context:
                                    try:
                                        value_73 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("get", 0.0, "get() {\n      return setOwnProperty(this, 'birthtime', dateFromMs(this.birthtimeMs));\n    }", False)
                                        local_t2p_l46185_60aa0b3067_73 = _roots.bind(_Cell(value_73))
                                    finally:
                                        _roots.heap.poll()
                                    value_75 = _roots.keep(local_t2p_l46185_60aa0b3067_73)
                                    value_76 = _roots.keep(value_75)
                                with _roots.heap.scope_context:
                                    try:
                                        value_77 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("set", 1.0, "set(value) {\n      setOwnProperty(this, 'birthtime', value);\n    }", False)
                                        local_t2p_l46186_f1bb912aaf_77 = _roots.bind(_Cell(value_77))
                                    finally:
                                        _roots.heap.poll()
                                    value_79 = _roots.keep(local_t2p_l46186_f1bb912aaf_77)
                                    value_80 = _roots.keep(value_79)
                                value_81 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("birthtime", True, True, False, True, value_72, value_76, value_80))
                                local_t2p_l46187_d145e5f033_81 = _roots.bind(_Cell(value_81))
                            value_83 = _roots.keep(local_t2p_l46187_d145e5f033_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 1.0, "function(property) {\n  if (isWindows && (property === S_IFIFO || property === S_IFBLK ||\n    property === S_IFSOCK)) {\n    return false;  // Some types are not available on Windows\n  }\n  return (this.mode & S_IFMT) === property;\n}", True)
                                        local_t2p_l46188_58538138f5_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        _roots.heap.poll()
                                    value_88 = _roots.keep(local_t2p_l46188_58538138f5_86)
                                    value_89 = _roots.keep(value_88)
                                with _roots.heap.scope_context:
                                    try:
                                        value_90 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46189_01bdbd360d_90 = _roots.bind(_Cell(value_90))
                                    finally:
                                        _roots.heap.poll()
                                    value_92 = _roots.keep(local_t2p_l46189_01bdbd360d_90)
                                    value_93 = _roots.keep(value_92)
                                with _roots.heap.scope_context:
                                    try:
                                        value_94 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46190_86fcd74f8a_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        _roots.heap.poll()
                                    value_96 = _roots.keep(local_t2p_l46190_86fcd74f8a_94)
                                    value_97 = _roots.keep(value_96)
                                value_98 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("_checkModeProperty", True, True, True, False, value_89, value_93, value_97))
                                local_t2p_l46191_0e04649d60_98 = _roots.bind(_Cell(value_98))
                            value_100 = _roots.keep(local_t2p_l46191_0e04649d60_98)
                            value_101 = _roots.keep(value_100)
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        value_103 = _roots.keep(_Vector([value_17, value_34, value_51, value_68, value_85, value_102], 6))
                        local_t2p_l46192_da95c3d953_103 = _roots.bind(_Cell(value_103))
                    value_105 = _roots.keep(local_t2p_l46192_da95c3d953_103)
                    value_106 = _roots.keep(value_105)
                _roots.operands[0].append(value_106)
                return value_106
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_electro_7b58a980dd(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_electro_7b58a980dd"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("StatsBase", 10.0, "function StatsBase(dev, mode, nlink, uid, gid, rdev, blksize,\n                   ino, size, blocks) {\n  this.dev = dev;\n  this.mode = mode;\n  this.nlink = nlink;\n  this.uid = uid;\n  this.gid = gid;\n  this.rdev = rdev;\n  this.blksize = blksize;\n  this.ino = ino;\n  this.size = size;\n  this.blocks = blocks;\n}", True)
                                        local_t2p_l46193_feaa44fb89_1 = _roots.bind(_Cell(value_1))
                                    finally:
                                        _roots.heap.poll()
                                    value_3 = _roots.keep(local_t2p_l46193_feaa44fb89_1)
                                    value_4 = _roots.keep(value_3)
                                with _roots.heap.scope_context:
                                    try:
                                        value_5 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46194_1e2d1b6865_5 = _roots.bind(_Cell(value_5))
                                    finally:
                                        _roots.heap.poll()
                                    value_7 = _roots.keep(local_t2p_l46194_1e2d1b6865_5)
                                    value_8 = _roots.keep(value_7)
                                with _roots.heap.scope_context:
                                    try:
                                        value_9 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46195_bc28d255e2_9 = _roots.bind(_Cell(value_9))
                                    finally:
                                        _roots.heap.poll()
                                    value_11 = _roots.keep(local_t2p_l46195_bc28d255e2_9)
                                    value_12 = _roots.keep(value_11)
                                value_13 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("constructor", False, True, True, False, value_4, value_8, value_12))
                                local_t2p_l46196_fc7d48c1ad_13 = _roots.bind(_Cell(value_13))
                            value_15 = _roots.keep(local_t2p_l46196_fc7d48c1ad_13)
                            value_16 = _roots.keep(value_15)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_18 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFDIR);\n}", True)
                                        local_t2p_l46197_4aab873124_18 = _roots.bind(_Cell(value_18))
                                    finally:
                                        _roots.heap.poll()
                                    value_20 = _roots.keep(local_t2p_l46197_4aab873124_18)
                                    value_21 = _roots.keep(value_20)
                                with _roots.heap.scope_context:
                                    try:
                                        value_22 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46198_dc21036a79_22 = _roots.bind(_Cell(value_22))
                                    finally:
                                        _roots.heap.poll()
                                    value_24 = _roots.keep(local_t2p_l46198_dc21036a79_22)
                                    value_25 = _roots.keep(value_24)
                                with _roots.heap.scope_context:
                                    try:
                                        value_26 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46199_19825e5b17_26 = _roots.bind(_Cell(value_26))
                                    finally:
                                        _roots.heap.poll()
                                    value_28 = _roots.keep(local_t2p_l46199_19825e5b17_26)
                                    value_29 = _roots.keep(value_28)
                                value_30 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isDirectory", True, True, True, False, value_21, value_25, value_29))
                                local_t2p_l46200_191929b792_30 = _roots.bind(_Cell(value_30))
                            value_32 = _roots.keep(local_t2p_l46200_191929b792_30)
                            value_33 = _roots.keep(value_32)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFREG);\n}", True)
                                        local_t2p_l46201_3dafa52de3_35 = _roots.bind(_Cell(value_35))
                                    finally:
                                        _roots.heap.poll()
                                    value_37 = _roots.keep(local_t2p_l46201_3dafa52de3_35)
                                    value_38 = _roots.keep(value_37)
                                with _roots.heap.scope_context:
                                    try:
                                        value_39 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46202_db8956d044_39 = _roots.bind(_Cell(value_39))
                                    finally:
                                        _roots.heap.poll()
                                    value_41 = _roots.keep(local_t2p_l46202_db8956d044_39)
                                    value_42 = _roots.keep(value_41)
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46203_e1f3573f3a_43 = _roots.bind(_Cell(value_43))
                                    finally:
                                        _roots.heap.poll()
                                    value_45 = _roots.keep(local_t2p_l46203_e1f3573f3a_43)
                                    value_46 = _roots.keep(value_45)
                                value_47 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isFile", True, True, True, False, value_38, value_42, value_46))
                                local_t2p_l46204_fb5c59802b_47 = _roots.bind(_Cell(value_47))
                            value_49 = _roots.keep(local_t2p_l46204_fb5c59802b_47)
                            value_50 = _roots.keep(value_49)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_52 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFBLK);\n}", True)
                                        local_t2p_l46205_2161fa615d_52 = _roots.bind(_Cell(value_52))
                                    finally:
                                        _roots.heap.poll()
                                    value_54 = _roots.keep(local_t2p_l46205_2161fa615d_52)
                                    value_55 = _roots.keep(value_54)
                                with _roots.heap.scope_context:
                                    try:
                                        value_56 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46206_ffb0c25ac9_56 = _roots.bind(_Cell(value_56))
                                    finally:
                                        _roots.heap.poll()
                                    value_58 = _roots.keep(local_t2p_l46206_ffb0c25ac9_56)
                                    value_59 = _roots.keep(value_58)
                                with _roots.heap.scope_context:
                                    try:
                                        value_60 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46207_e761d8177d_60 = _roots.bind(_Cell(value_60))
                                    finally:
                                        _roots.heap.poll()
                                    value_62 = _roots.keep(local_t2p_l46207_e761d8177d_60)
                                    value_63 = _roots.keep(value_62)
                                value_64 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isBlockDevice", True, True, True, False, value_55, value_59, value_63))
                                local_t2p_l46208_a4449e4a2e_64 = _roots.bind(_Cell(value_64))
                            value_66 = _roots.keep(local_t2p_l46208_a4449e4a2e_64)
                            value_67 = _roots.keep(value_66)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_69 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFCHR);\n}", True)
                                        local_t2p_l46209_252fb42918_69 = _roots.bind(_Cell(value_69))
                                    finally:
                                        _roots.heap.poll()
                                    value_71 = _roots.keep(local_t2p_l46209_252fb42918_69)
                                    value_72 = _roots.keep(value_71)
                                with _roots.heap.scope_context:
                                    try:
                                        value_73 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46210_d335cf5f1e_73 = _roots.bind(_Cell(value_73))
                                    finally:
                                        _roots.heap.poll()
                                    value_75 = _roots.keep(local_t2p_l46210_d335cf5f1e_73)
                                    value_76 = _roots.keep(value_75)
                                with _roots.heap.scope_context:
                                    try:
                                        value_77 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46211_5f11a5ca81_77 = _roots.bind(_Cell(value_77))
                                    finally:
                                        _roots.heap.poll()
                                    value_79 = _roots.keep(local_t2p_l46211_5f11a5ca81_77)
                                    value_80 = _roots.keep(value_79)
                                value_81 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isCharacterDevice", True, True, True, False, value_72, value_76, value_80))
                                local_t2p_l46212_afccefbd97_81 = _roots.bind(_Cell(value_81))
                            value_83 = _roots.keep(local_t2p_l46212_afccefbd97_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFLNK);\n}", True)
                                        local_t2p_l46213_a46cb160b7_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        _roots.heap.poll()
                                    value_88 = _roots.keep(local_t2p_l46213_a46cb160b7_86)
                                    value_89 = _roots.keep(value_88)
                                with _roots.heap.scope_context:
                                    try:
                                        value_90 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46214_2fcbd7e7e4_90 = _roots.bind(_Cell(value_90))
                                    finally:
                                        _roots.heap.poll()
                                    value_92 = _roots.keep(local_t2p_l46214_2fcbd7e7e4_90)
                                    value_93 = _roots.keep(value_92)
                                with _roots.heap.scope_context:
                                    try:
                                        value_94 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46215_f6a6dd0f0c_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        _roots.heap.poll()
                                    value_96 = _roots.keep(local_t2p_l46215_f6a6dd0f0c_94)
                                    value_97 = _roots.keep(value_96)
                                value_98 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isSymbolicLink", True, True, True, False, value_89, value_93, value_97))
                                local_t2p_l46216_bfd6bee000_98 = _roots.bind(_Cell(value_98))
                            value_100 = _roots.keep(local_t2p_l46216_bfd6bee000_98)
                            value_101 = _roots.keep(value_100)
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_103 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFIFO);\n}", True)
                                        local_t2p_l46217_8035903c8c_103 = _roots.bind(_Cell(value_103))
                                    finally:
                                        _roots.heap.poll()
                                    value_105 = _roots.keep(local_t2p_l46217_8035903c8c_103)
                                    value_106 = _roots.keep(value_105)
                                with _roots.heap.scope_context:
                                    try:
                                        value_107 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46218_43e61c5495_107 = _roots.bind(_Cell(value_107))
                                    finally:
                                        _roots.heap.poll()
                                    value_109 = _roots.keep(local_t2p_l46218_43e61c5495_107)
                                    value_110 = _roots.keep(value_109)
                                with _roots.heap.scope_context:
                                    try:
                                        value_111 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46219_0a524d547c_111 = _roots.bind(_Cell(value_111))
                                    finally:
                                        _roots.heap.poll()
                                    value_113 = _roots.keep(local_t2p_l46219_0a524d547c_111)
                                    value_114 = _roots.keep(value_113)
                                value_115 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isFIFO", True, True, True, False, value_106, value_110, value_114))
                                local_t2p_l46220_319fab3183_115 = _roots.bind(_Cell(value_115))
                            value_117 = _roots.keep(local_t2p_l46220_319fab3183_115)
                            value_118 = _roots.keep(value_117)
                        value_119 = _Cell(value_118)
                        _roots.operands[-1].append(value_119)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_120 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "function() {\n  return this._checkModeProperty(S_IFSOCK);\n}", True)
                                        local_t2p_l46221_6ab129e6fd_120 = _roots.bind(_Cell(value_120))
                                    finally:
                                        _roots.heap.poll()
                                    value_122 = _roots.keep(local_t2p_l46221_6ab129e6fd_120)
                                    value_123 = _roots.keep(value_122)
                                with _roots.heap.scope_context:
                                    try:
                                        value_124 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46222_b91d35e996_124 = _roots.bind(_Cell(value_124))
                                    finally:
                                        _roots.heap.poll()
                                    value_126 = _roots.keep(local_t2p_l46222_b91d35e996_124)
                                    value_127 = _roots.keep(value_126)
                                with _roots.heap.scope_context:
                                    try:
                                        value_128 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46223_fa19ce7663_128 = _roots.bind(_Cell(value_128))
                                    finally:
                                        _roots.heap.poll()
                                    value_130 = _roots.keep(local_t2p_l46223_fa19ce7663_128)
                                    value_131 = _roots.keep(value_130)
                                value_132 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("isSocket", True, True, True, False, value_123, value_127, value_131))
                                local_t2p_l46224_270586bc07_132 = _roots.bind(_Cell(value_132))
                            value_134 = _roots.keep(local_t2p_l46224_270586bc07_132)
                            value_135 = _roots.keep(value_134)
                        value_136 = _Cell(value_135)
                        _roots.operands[-1].append(value_136)
                        value_137 = _roots.keep(_Vector([value_17, value_34, value_51, value_68, value_85, value_102, value_119, value_136], 8))
                        local_t2p_l46225_376c082b72_137 = _roots.bind(_Cell(value_137))
                    value_139 = _roots.keep(local_t2p_l46225_376c082b72_137)
                    value_140 = _roots.keep(value_139)
                _roots.operands[0].append(value_140)
                return value_140
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_electro_d866a26251(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_electro_d866a26251"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_1 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46226_1ed9517149_1 = _roots.bind(_Cell(value_1))
                                    finally:
                                        _roots.heap.poll()
                                    value_3 = _roots.keep(local_t2p_l46226_1ed9517149_1)
                                    value_4 = _roots.keep(value_3)
                                with _roots.heap.scope_context:
                                    try:
                                        value_5 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46227_9c892e8888_5 = _roots.bind(_Cell(value_5))
                                    finally:
                                        _roots.heap.poll()
                                    value_7 = _roots.keep(local_t2p_l46227_9c892e8888_5)
                                    value_8 = _roots.keep(value_7)
                                with _roots.heap.scope_context:
                                    try:
                                        value_9 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46228_976f717416_9 = _roots.bind(_Cell(value_9))
                                    finally:
                                        _roots.heap.poll()
                                    value_11 = _roots.keep(local_t2p_l46228_976f717416_9)
                                    value_12 = _roots.keep(value_11)
                                value_13 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("dev", True, True, True, False, value_4, value_8, value_12))
                                local_t2p_l46229_f3cddc99dc_13 = _roots.bind(_Cell(value_13))
                            value_15 = _roots.keep(local_t2p_l46229_f3cddc99dc_13)
                            value_16 = _roots.keep(value_15)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_18 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46230_68922a828e_18 = _roots.bind(_Cell(value_18))
                                    finally:
                                        _roots.heap.poll()
                                    value_20 = _roots.keep(local_t2p_l46230_68922a828e_18)
                                    value_21 = _roots.keep(value_20)
                                with _roots.heap.scope_context:
                                    try:
                                        value_22 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46231_a162c6a25a_22 = _roots.bind(_Cell(value_22))
                                    finally:
                                        _roots.heap.poll()
                                    value_24 = _roots.keep(local_t2p_l46231_a162c6a25a_22)
                                    value_25 = _roots.keep(value_24)
                                with _roots.heap.scope_context:
                                    try:
                                        value_26 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46232_2d04126d64_26 = _roots.bind(_Cell(value_26))
                                    finally:
                                        _roots.heap.poll()
                                    value_28 = _roots.keep(local_t2p_l46232_2d04126d64_26)
                                    value_29 = _roots.keep(value_28)
                                value_30 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("mode", True, True, True, False, value_21, value_25, value_29))
                                local_t2p_l46233_948d03c410_30 = _roots.bind(_Cell(value_30))
                            value_32 = _roots.keep(local_t2p_l46233_948d03c410_30)
                            value_33 = _roots.keep(value_32)
                        value_34 = _Cell(value_33)
                        _roots.operands[-1].append(value_34)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46234_657ba7d400_35 = _roots.bind(_Cell(value_35))
                                    finally:
                                        _roots.heap.poll()
                                    value_37 = _roots.keep(local_t2p_l46234_657ba7d400_35)
                                    value_38 = _roots.keep(value_37)
                                with _roots.heap.scope_context:
                                    try:
                                        value_39 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46235_28249979e3_39 = _roots.bind(_Cell(value_39))
                                    finally:
                                        _roots.heap.poll()
                                    value_41 = _roots.keep(local_t2p_l46235_28249979e3_39)
                                    value_42 = _roots.keep(value_41)
                                with _roots.heap.scope_context:
                                    try:
                                        value_43 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46236_f472b8e0e9_43 = _roots.bind(_Cell(value_43))
                                    finally:
                                        _roots.heap.poll()
                                    value_45 = _roots.keep(local_t2p_l46236_f472b8e0e9_43)
                                    value_46 = _roots.keep(value_45)
                                value_47 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("nlink", True, True, True, False, value_38, value_42, value_46))
                                local_t2p_l46237_4cd388b1b2_47 = _roots.bind(_Cell(value_47))
                            value_49 = _roots.keep(local_t2p_l46237_4cd388b1b2_47)
                            value_50 = _roots.keep(value_49)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_52 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46238_35ec88b8a1_52 = _roots.bind(_Cell(value_52))
                                    finally:
                                        _roots.heap.poll()
                                    value_54 = _roots.keep(local_t2p_l46238_35ec88b8a1_52)
                                    value_55 = _roots.keep(value_54)
                                with _roots.heap.scope_context:
                                    try:
                                        value_56 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46239_a7f8998e06_56 = _roots.bind(_Cell(value_56))
                                    finally:
                                        _roots.heap.poll()
                                    value_58 = _roots.keep(local_t2p_l46239_a7f8998e06_56)
                                    value_59 = _roots.keep(value_58)
                                with _roots.heap.scope_context:
                                    try:
                                        value_60 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46240_7f008d3a10_60 = _roots.bind(_Cell(value_60))
                                    finally:
                                        _roots.heap.poll()
                                    value_62 = _roots.keep(local_t2p_l46240_7f008d3a10_60)
                                    value_63 = _roots.keep(value_62)
                                value_64 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("uid", True, True, True, False, value_55, value_59, value_63))
                                local_t2p_l46241_8f3b2b2935_64 = _roots.bind(_Cell(value_64))
                            value_66 = _roots.keep(local_t2p_l46241_8f3b2b2935_64)
                            value_67 = _roots.keep(value_66)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_69 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46242_0efd84530a_69 = _roots.bind(_Cell(value_69))
                                    finally:
                                        _roots.heap.poll()
                                    value_71 = _roots.keep(local_t2p_l46242_0efd84530a_69)
                                    value_72 = _roots.keep(value_71)
                                with _roots.heap.scope_context:
                                    try:
                                        value_73 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46243_86f6d1f87c_73 = _roots.bind(_Cell(value_73))
                                    finally:
                                        _roots.heap.poll()
                                    value_75 = _roots.keep(local_t2p_l46243_86f6d1f87c_73)
                                    value_76 = _roots.keep(value_75)
                                with _roots.heap.scope_context:
                                    try:
                                        value_77 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46244_b0853a971e_77 = _roots.bind(_Cell(value_77))
                                    finally:
                                        _roots.heap.poll()
                                    value_79 = _roots.keep(local_t2p_l46244_b0853a971e_77)
                                    value_80 = _roots.keep(value_79)
                                value_81 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("gid", True, True, True, False, value_72, value_76, value_80))
                                local_t2p_l46245_af0916c548_81 = _roots.bind(_Cell(value_81))
                            value_83 = _roots.keep(local_t2p_l46245_af0916c548_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46246_ad17243fb9_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        _roots.heap.poll()
                                    value_88 = _roots.keep(local_t2p_l46246_ad17243fb9_86)
                                    value_89 = _roots.keep(value_88)
                                with _roots.heap.scope_context:
                                    try:
                                        value_90 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46247_95e3290276_90 = _roots.bind(_Cell(value_90))
                                    finally:
                                        _roots.heap.poll()
                                    value_92 = _roots.keep(local_t2p_l46247_95e3290276_90)
                                    value_93 = _roots.keep(value_92)
                                with _roots.heap.scope_context:
                                    try:
                                        value_94 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46248_ddb0bbd07f_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        _roots.heap.poll()
                                    value_96 = _roots.keep(local_t2p_l46248_ddb0bbd07f_94)
                                    value_97 = _roots.keep(value_96)
                                value_98 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("rdev", True, True, True, False, value_89, value_93, value_97))
                                local_t2p_l46249_fdd798dc2d_98 = _roots.bind(_Cell(value_98))
                            value_100 = _roots.keep(local_t2p_l46249_fdd798dc2d_98)
                            value_101 = _roots.keep(value_100)
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_103 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46250_b509b2eccd_103 = _roots.bind(_Cell(value_103))
                                    finally:
                                        _roots.heap.poll()
                                    value_105 = _roots.keep(local_t2p_l46250_b509b2eccd_103)
                                    value_106 = _roots.keep(value_105)
                                with _roots.heap.scope_context:
                                    try:
                                        value_107 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46251_9750579fdc_107 = _roots.bind(_Cell(value_107))
                                    finally:
                                        _roots.heap.poll()
                                    value_109 = _roots.keep(local_t2p_l46251_9750579fdc_107)
                                    value_110 = _roots.keep(value_109)
                                with _roots.heap.scope_context:
                                    try:
                                        value_111 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46252_a73eb0426d_111 = _roots.bind(_Cell(value_111))
                                    finally:
                                        _roots.heap.poll()
                                    value_113 = _roots.keep(local_t2p_l46252_a73eb0426d_111)
                                    value_114 = _roots.keep(value_113)
                                value_115 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("blksize", True, True, True, False, value_106, value_110, value_114))
                                local_t2p_l46253_83f99b3141_115 = _roots.bind(_Cell(value_115))
                            value_117 = _roots.keep(local_t2p_l46253_83f99b3141_115)
                            value_118 = _roots.keep(value_117)
                        value_119 = _Cell(value_118)
                        _roots.operands[-1].append(value_119)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_120 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46254_b074f6af09_120 = _roots.bind(_Cell(value_120))
                                    finally:
                                        _roots.heap.poll()
                                    value_122 = _roots.keep(local_t2p_l46254_b074f6af09_120)
                                    value_123 = _roots.keep(value_122)
                                with _roots.heap.scope_context:
                                    try:
                                        value_124 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46255_576ad0a4d4_124 = _roots.bind(_Cell(value_124))
                                    finally:
                                        _roots.heap.poll()
                                    value_126 = _roots.keep(local_t2p_l46255_576ad0a4d4_124)
                                    value_127 = _roots.keep(value_126)
                                with _roots.heap.scope_context:
                                    try:
                                        value_128 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46256_de142d2a13_128 = _roots.bind(_Cell(value_128))
                                    finally:
                                        _roots.heap.poll()
                                    value_130 = _roots.keep(local_t2p_l46256_de142d2a13_128)
                                    value_131 = _roots.keep(value_130)
                                value_132 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("ino", True, True, True, False, value_123, value_127, value_131))
                                local_t2p_l46257_a0643c6602_132 = _roots.bind(_Cell(value_132))
                            value_134 = _roots.keep(local_t2p_l46257_a0643c6602_132)
                            value_135 = _roots.keep(value_134)
                        value_136 = _Cell(value_135)
                        _roots.operands[-1].append(value_136)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_137 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46258_a83feba907_137 = _roots.bind(_Cell(value_137))
                                    finally:
                                        _roots.heap.poll()
                                    value_139 = _roots.keep(local_t2p_l46258_a83feba907_137)
                                    value_140 = _roots.keep(value_139)
                                with _roots.heap.scope_context:
                                    try:
                                        value_141 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46259_72b60eaf5b_141 = _roots.bind(_Cell(value_141))
                                    finally:
                                        _roots.heap.poll()
                                    value_143 = _roots.keep(local_t2p_l46259_72b60eaf5b_141)
                                    value_144 = _roots.keep(value_143)
                                with _roots.heap.scope_context:
                                    try:
                                        value_145 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46260_142468418d_145 = _roots.bind(_Cell(value_145))
                                    finally:
                                        _roots.heap.poll()
                                    value_147 = _roots.keep(local_t2p_l46260_142468418d_145)
                                    value_148 = _roots.keep(value_147)
                                value_149 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("size", True, True, True, False, value_140, value_144, value_148))
                                local_t2p_l46261_522ae07e20_149 = _roots.bind(_Cell(value_149))
                            value_151 = _roots.keep(local_t2p_l46261_522ae07e20_149)
                            value_152 = _roots.keep(value_151)
                        value_153 = _Cell(value_152)
                        _roots.operands[-1].append(value_153)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_154 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46262_82469123c5_154 = _roots.bind(_Cell(value_154))
                                    finally:
                                        _roots.heap.poll()
                                    value_156 = _roots.keep(local_t2p_l46262_82469123c5_154)
                                    value_157 = _roots.keep(value_156)
                                with _roots.heap.scope_context:
                                    try:
                                        value_158 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46263_8c7dd9d3dd_158 = _roots.bind(_Cell(value_158))
                                    finally:
                                        _roots.heap.poll()
                                    value_160 = _roots.keep(local_t2p_l46263_8c7dd9d3dd_158)
                                    value_161 = _roots.keep(value_160)
                                with _roots.heap.scope_context:
                                    try:
                                        value_162 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46264_b63ca0ebf8_162 = _roots.bind(_Cell(value_162))
                                    finally:
                                        _roots.heap.poll()
                                    value_164 = _roots.keep(local_t2p_l46264_b63ca0ebf8_162)
                                    value_165 = _roots.keep(value_164)
                                value_166 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("blocks", True, True, True, False, value_157, value_161, value_165))
                                local_t2p_l46265_81b22c4826_166 = _roots.bind(_Cell(value_166))
                            value_168 = _roots.keep(local_t2p_l46265_81b22c4826_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_171 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46266_cedb773497_171 = _roots.bind(_Cell(value_171))
                                    finally:
                                        _roots.heap.poll()
                                    value_173 = _roots.keep(local_t2p_l46266_cedb773497_171)
                                    value_174 = _roots.keep(value_173)
                                with _roots.heap.scope_context:
                                    try:
                                        value_175 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46267_9062b8af5d_175 = _roots.bind(_Cell(value_175))
                                    finally:
                                        _roots.heap.poll()
                                    value_177 = _roots.keep(local_t2p_l46267_9062b8af5d_175)
                                    value_178 = _roots.keep(value_177)
                                with _roots.heap.scope_context:
                                    try:
                                        value_179 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46268_9dcb23a105_179 = _roots.bind(_Cell(value_179))
                                    finally:
                                        _roots.heap.poll()
                                    value_181 = _roots.keep(local_t2p_l46268_9dcb23a105_179)
                                    value_182 = _roots.keep(value_181)
                                value_183 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("atimeMs", True, True, True, False, value_174, value_178, value_182))
                                local_t2p_l46269_c6d2fa59fa_183 = _roots.bind(_Cell(value_183))
                            value_185 = _roots.keep(local_t2p_l46269_c6d2fa59fa_183)
                            value_186 = _roots.keep(value_185)
                        value_187 = _Cell(value_186)
                        _roots.operands[-1].append(value_187)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_188 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46270_5f03240d32_188 = _roots.bind(_Cell(value_188))
                                    finally:
                                        _roots.heap.poll()
                                    value_190 = _roots.keep(local_t2p_l46270_5f03240d32_188)
                                    value_191 = _roots.keep(value_190)
                                with _roots.heap.scope_context:
                                    try:
                                        value_192 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46271_cf274f5cb7_192 = _roots.bind(_Cell(value_192))
                                    finally:
                                        _roots.heap.poll()
                                    value_194 = _roots.keep(local_t2p_l46271_cf274f5cb7_192)
                                    value_195 = _roots.keep(value_194)
                                with _roots.heap.scope_context:
                                    try:
                                        value_196 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46272_8e1bd94e8e_196 = _roots.bind(_Cell(value_196))
                                    finally:
                                        _roots.heap.poll()
                                    value_198 = _roots.keep(local_t2p_l46272_8e1bd94e8e_196)
                                    value_199 = _roots.keep(value_198)
                                value_200 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("mtimeMs", True, True, True, False, value_191, value_195, value_199))
                                local_t2p_l46273_62eddd2d16_200 = _roots.bind(_Cell(value_200))
                            value_202 = _roots.keep(local_t2p_l46273_62eddd2d16_200)
                            value_203 = _roots.keep(value_202)
                        value_204 = _Cell(value_203)
                        _roots.operands[-1].append(value_204)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_205 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46274_3648cf21c2_205 = _roots.bind(_Cell(value_205))
                                    finally:
                                        _roots.heap.poll()
                                    value_207 = _roots.keep(local_t2p_l46274_3648cf21c2_205)
                                    value_208 = _roots.keep(value_207)
                                with _roots.heap.scope_context:
                                    try:
                                        value_209 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46275_056cce0940_209 = _roots.bind(_Cell(value_209))
                                    finally:
                                        _roots.heap.poll()
                                    value_211 = _roots.keep(local_t2p_l46275_056cce0940_209)
                                    value_212 = _roots.keep(value_211)
                                with _roots.heap.scope_context:
                                    try:
                                        value_213 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46276_8716d0e18f_213 = _roots.bind(_Cell(value_213))
                                    finally:
                                        _roots.heap.poll()
                                    value_215 = _roots.keep(local_t2p_l46276_8716d0e18f_213)
                                    value_216 = _roots.keep(value_215)
                                value_217 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("ctimeMs", True, True, True, False, value_208, value_212, value_216))
                                local_t2p_l46277_88a530a6a6_217 = _roots.bind(_Cell(value_217))
                            value_219 = _roots.keep(local_t2p_l46277_88a530a6a6_217)
                            value_220 = _roots.keep(value_219)
                        value_221 = _Cell(value_220)
                        _roots.operands[-1].append(value_221)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_222 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46278_45bc0132cb_222 = _roots.bind(_Cell(value_222))
                                    finally:
                                        _roots.heap.poll()
                                    value_224 = _roots.keep(local_t2p_l46278_45bc0132cb_222)
                                    value_225 = _roots.keep(value_224)
                                with _roots.heap.scope_context:
                                    try:
                                        value_226 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46279_390592e2e6_226 = _roots.bind(_Cell(value_226))
                                    finally:
                                        _roots.heap.poll()
                                    value_228 = _roots.keep(local_t2p_l46279_390592e2e6_226)
                                    value_229 = _roots.keep(value_228)
                                with _roots.heap.scope_context:
                                    try:
                                        value_230 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 0.0, "", False)
                                        local_t2p_l46280_a170160477_230 = _roots.bind(_Cell(value_230))
                                    finally:
                                        _roots.heap.poll()
                                    value_232 = _roots.keep(local_t2p_l46280_a170160477_230)
                                    value_233 = _roots.keep(value_232)
                                value_234 = _roots.keep(Type_t2p_rt_node_fs_stats_metadata_ts_StatsPr_66f9ee248e("birthtimeMs", True, True, True, False, value_225, value_229, value_233))
                                local_t2p_l46281_867a55ec55_234 = _roots.bind(_Cell(value_234))
                            value_236 = _roots.keep(local_t2p_l46281_867a55ec55_234)
                            value_237 = _roots.keep(value_236)
                        value_238 = _Cell(value_237)
                        _roots.operands[-1].append(value_238)
                        value_239 = _roots.keep(_Vector([value_17, value_34, value_51, value_68, value_85, value_102, value_119, value_136, value_153, value_170, value_187, value_204, value_221, value_238], 14))
                        local_t2p_l46282_5c46ab29dd_239 = _roots.bind(_Cell(value_239))
                    value_241 = _roots.keep(local_t2p_l46282_5c46ab29dd_239)
                    value_242 = _roots.keep(value_241)
                _roots.operands[0].append(value_242)
                return value_242
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_electro_d03c93693a(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_electro_d03c93693a"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 2.0, "(t,e)=>{const r=splitPath(t);if(!r.isAsar)return o(t,e);const{asarPath:s,filePath:n}=r,i=getOrCreateArchive(s);if(!i){if(shouldThrowStatError(e))throw createError(\"INVALID_ARCHIVE\",{asarPath:s});return null}const a=i.stat(n);if(!a){if(shouldThrowStatError(e))throw createError(\"NOT_FOUND\",{asarPath:s,filePath:n});return null}return asarStatsToFsStats(a,e)}", False)
                        local_t2p_l46283_08534e2882_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46283_08534e2882_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_electro_1595e042c4(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_electro_1595e042c4"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsMe_5f8bab5ae6("", 2.0, "function(r,s){const n=splitPath(r);if(!n.isAsar)return t.apply(this,arguments);const{asarPath:a,filePath:o}=n,c=getOrCreateArchive(a);if(!c)throw createError(\"INVALID_ARCHIVE\",{asarPath:a});const l=c.realpath(o);if(!1===l)throw createError(\"NOT_FOUND\",{asarPath:a,filePath:o});let u=e.get(a);return void 0===u&&(u=String(t(a)),e.set(a,u)),encodeRealpathResult(i.join(u,l),s)}", True)
                        local_t2p_l46284_84f5bef100_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46284_84f5bef100_1)
                    value_4 = _roots.keep(value_3)
                _roots.operands[0].append(value_4)
                return value_4
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_statsMo_f7d44dd415(state) -> float:
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_statsMo_f7d44dd415"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = 61440.0
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_fs_stats_metadata_ts_statsKi_d1942e1664(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_statsKi_d1942e1664"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsKi_584e4932b1("isDirectory", 16384.0)
                                local_t2p_l46285_27b5ecb126_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l46285_27b5ecb126_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsKi_584e4932b1("isFile", 32768.0)
                                local_t2p_l46286_12665676ad_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l46286_12665676ad_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsKi_584e4932b1("isBlockDevice", 24576.0)
                                local_t2p_l46287_2513659c51_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l46287_2513659c51_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsKi_584e4932b1("isCharacterDevice", 8192.0)
                                local_t2p_l46288_17707d84cf_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l46288_17707d84cf_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsKi_584e4932b1("isSymbolicLink", 40960.0)
                                local_t2p_l46289_229307d509_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l46289_229307d509_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsKi_584e4932b1("isFIFO", 4096.0)
                                local_t2p_l46290_7699b3fcc7_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l46290_7699b3fcc7_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_node_fs_stats_metadata_ts_StatsKi_584e4932b1("isSocket", 49152.0)
                                local_t2p_l46291_3ca3d9465c_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l46291_3ca3d9465c_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35], 7))
                        local_t2p_l46292_7088dd435b_36 = _roots.bind(_Cell(value_36))
                    value_38 = _roots.keep(local_t2p_l46292_7088dd435b_36)
                    value_39 = _roots.keep(value_38)
                _roots.operands[0].append(value_39)
                return value_39
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_34ee7c3c86(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_34ee7c3c86"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_nodeSta_aafcd794de(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_bf0d1da949(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_bf0d1da949"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_nodeSta_bc83ae8bd7(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_4106dc31a7(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_4106dc31a7"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_nodeSta_078a29625f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_23b4c59593(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_23b4c59593"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_nodeLst_0984a72820(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_490323b89c(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_490323b89c"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_nodeRea_e17520454a(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_19c0b38409(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_19c0b38409"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_electro_10a8d52566(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_2e34ae0fb0(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_2e34ae0fb0"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_electro_7b58a980dd(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_03fad32ba2(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_03fad32ba2"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_electro_d866a26251(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_9cfa332a1f(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_9cfa332a1f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_electro_d03c93693a(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_2d732dcafb(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_2d732dcafb"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_electro_1595e042c4(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_3a1fe3d3a2(state) -> float:
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_3a1fe3d3a2"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_statsMo_f7d44dd415(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_506cb90771(state):
    "Generated function: fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_506cb90771"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_stats_metadata_ts_statsKi_d1942e1664(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
