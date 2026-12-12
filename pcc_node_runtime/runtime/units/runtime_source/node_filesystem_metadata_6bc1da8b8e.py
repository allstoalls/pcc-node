# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635356636363639366336353733373937333734363536643566366436353734363136343631373436313566373437335f7334653666363436353436363936633635373337393733373436353664343537323732366637323532366637373566333533303332"
    __slots__ = ()

    def __init__(self, field0, field1, field2):
        self._fields = [field0, field1, field2]
        self._addressed = 0

    @property
    def _slot_code_5694d08a2e(self):
        return self._cell(0)

    @property
    def _slot_errno_3c0b378b6f(self):
        return self._cell(1)

    @property
    def _slot_message_ab530a13e4(self):
        return self._cell(2)

def fn_t2p_rt_node_filesystem_metadata_ts_nodeF_0164fe0a9f(state) -> str:
    "Generated function: fn_t2p_rt_node_filesystem_metadata_ts_nodeF_0164fe0a9f"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "async function access(path, mode = F_OK) {\n  return await PromisePrototypeThen(\n    binding.access(getValidatedPath(path), mode, kUsePromises),\n    undefined,\n    handleErrorFromBinding,\n  );\n}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_filesystem_metadata_ts_elect_ace5e77154(state) -> str:
    "Generated function: fn_t2p_rt_node_filesystem_metadata_ts_elect_ace5e77154"
    with state._heap.lock:
        _leaf_result = None
        try:
            _leaf_result = "function(e,r){if(!splitPath(e).isAsar)return S.apply(this,arguments);return a.promisify(t.access)(e,r)}"
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn_t2p_rt_node_filesystem_metadata_ts_nodeF_af4bf34566(state):
    "Generated function: fn_t2p_rt_node_filesystem_metadata_ts_nodeF_af4bf34566"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = -(13.0)
                                value_2 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EACCES", value_1, "permission denied")
                                local_t2p_l45871_9b9f261461_2 = _roots.bind(_Cell(value_2))
                            finally:
                                _roots.heap.poll()
                            value_4 = _roots.keep(local_t2p_l45871_9b9f261461_2)
                            value_5 = _roots.keep(value_4)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        with _roots.heap.scope_context:
                            try:
                                value_7 = -(1.0)
                                value_8 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EPERM", value_7, "operation not permitted")
                                local_t2p_l45872_9cb474fcfa_8 = _roots.bind(_Cell(value_8))
                            finally:
                                _roots.heap.poll()
                            value_10 = _roots.keep(local_t2p_l45872_9cb474fcfa_8)
                            value_11 = _roots.keep(value_10)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        with _roots.heap.scope_context:
                            try:
                                value_13 = -(2.0)
                                value_14 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOENT", value_13, "no such file or directory")
                                local_t2p_l45873_e103e7fd09_14 = _roots.bind(_Cell(value_14))
                            finally:
                                _roots.heap.poll()
                            value_16 = _roots.keep(local_t2p_l45873_e103e7fd09_14)
                            value_17 = _roots.keep(value_16)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        with _roots.heap.scope_context:
                            try:
                                value_19 = -(20.0)
                                value_20 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOTDIR", value_19, "not a directory")
                                local_t2p_l45874_9db9d7d640_20 = _roots.bind(_Cell(value_20))
                            finally:
                                _roots.heap.poll()
                            value_22 = _roots.keep(local_t2p_l45874_9db9d7d640_20)
                            value_23 = _roots.keep(value_22)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        with _roots.heap.scope_context:
                            try:
                                value_25 = -(62.0)
                                value_26 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ELOOP", value_25, "too many symbolic links encountered")
                                local_t2p_l45875_bdfa808fc3_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l45875_bdfa808fc3_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = -(63.0)
                                value_32 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENAMETOOLONG", value_31, "name too long")
                                local_t2p_l45876_74daf767ac_32 = _roots.bind(_Cell(value_32))
                            finally:
                                _roots.heap.poll()
                            value_34 = _roots.keep(local_t2p_l45876_74daf767ac_32)
                            value_35 = _roots.keep(value_34)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        with _roots.heap.scope_context:
                            try:
                                value_37 = -(5.0)
                                value_38 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EIO", value_37, "i/o error")
                                local_t2p_l45877_35b810f222_38 = _roots.bind(_Cell(value_38))
                            finally:
                                _roots.heap.poll()
                            value_40 = _roots.keep(local_t2p_l45877_35b810f222_38)
                            value_41 = _roots.keep(value_40)
                        value_42 = _Cell(value_41)
                        _roots.operands[-1].append(value_42)
                        with _roots.heap.scope_context:
                            try:
                                value_43 = -(22.0)
                                value_44 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EINVAL", value_43, "invalid argument")
                                local_t2p_l45878_ee036dfbe0_44 = _roots.bind(_Cell(value_44))
                            finally:
                                _roots.heap.poll()
                            value_46 = _roots.keep(local_t2p_l45878_ee036dfbe0_44)
                            value_47 = _roots.keep(value_46)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        with _roots.heap.scope_context:
                            try:
                                value_49 = -(4.0)
                                value_50 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EINTR", value_49, "interrupted system call")
                                local_t2p_l45879_cea8383f72_50 = _roots.bind(_Cell(value_50))
                            finally:
                                _roots.heap.poll()
                            value_52 = _roots.keep(local_t2p_l45879_cea8383f72_50)
                            value_53 = _roots.keep(value_52)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        with _roots.heap.scope_context:
                            try:
                                value_55 = -(30.0)
                                value_56 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EROFS", value_55, "read-only file system")
                                local_t2p_l45880_fd72f7eb08_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l45880_fd72f7eb08_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = -(28.0)
                                value_62 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENOSPC", value_61, "no space left on device")
                                local_t2p_l45881_0729e28f66_62 = _roots.bind(_Cell(value_62))
                            finally:
                                _roots.heap.poll()
                            value_64 = _roots.keep(local_t2p_l45881_0729e28f66_62)
                            value_65 = _roots.keep(value_64)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        with _roots.heap.scope_context:
                            try:
                                value_67 = -(24.0)
                                value_68 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EMFILE", value_67, "too many open files")
                                local_t2p_l45882_6156d7bcda_68 = _roots.bind(_Cell(value_68))
                            finally:
                                _roots.heap.poll()
                            value_70 = _roots.keep(local_t2p_l45882_6156d7bcda_68)
                            value_71 = _roots.keep(value_70)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        with _roots.heap.scope_context:
                            try:
                                value_73 = -(23.0)
                                value_74 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("ENFILE", value_73, "file table overflow")
                                local_t2p_l45883_88084a74af_74 = _roots.bind(_Cell(value_74))
                            finally:
                                _roots.heap.poll()
                            value_76 = _roots.keep(local_t2p_l45883_88084a74af_74)
                            value_77 = _roots.keep(value_76)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        with _roots.heap.scope_context:
                            try:
                                value_79 = -(9.0)
                                value_80 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EBADF", value_79, "bad file descriptor")
                                local_t2p_l45884_a2b9fb22de_80 = _roots.bind(_Cell(value_80))
                            finally:
                                _roots.heap.poll()
                            value_82 = _roots.keep(local_t2p_l45884_a2b9fb22de_80)
                            value_83 = _roots.keep(value_82)
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        with _roots.heap.scope_context:
                            try:
                                value_85 = -(21.0)
                                value_86 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EISDIR", value_85, "illegal operation on a directory")
                                local_t2p_l45885_cf15a79ba2_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l45885_cf15a79ba2_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = -(17.0)
                                value_92 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EEXIST", value_91, "file already exists")
                                local_t2p_l45886_1fed953924_92 = _roots.bind(_Cell(value_92))
                            finally:
                                _roots.heap.poll()
                            value_94 = _roots.keep(local_t2p_l45886_1fed953924_92)
                            value_95 = _roots.keep(value_94)
                        value_96 = _Cell(value_95)
                        _roots.operands[-1].append(value_96)
                        with _roots.heap.scope_context:
                            try:
                                value_97 = -(27.0)
                                value_98 = Type_t2p_rt_node_filesystem_metadata_ts_NodeF_58fb479a24("EFBIG", value_97, "file too large")
                                local_t2p_l45887_1dddc4ba30_98 = _roots.bind(_Cell(value_98))
                            finally:
                                _roots.heap.poll()
                            value_100 = _roots.keep(local_t2p_l45887_1dddc4ba30_98)
                            value_101 = _roots.keep(value_100)
                        value_102 = _Cell(value_101)
                        _roots.operands[-1].append(value_102)
                        value_103 = _roots.keep(_Vector([value_6, value_12, value_18, value_24, value_30, value_36, value_42, value_48, value_54, value_60, value_66, value_72, value_78, value_84, value_90, value_96, value_102], 17))
                        local_t2p_l45888_65d446b128_103 = _roots.bind(_Cell(value_103))
                    value_105 = _roots.keep(local_t2p_l45888_65d446b128_103)
                    value_106 = _roots.keep(value_105)
                _roots.operands[0].append(value_106)
                return value_106
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_metadata_ts_t2p_u_80ba904ba2(state) -> str:
    "Generated function: fn_t2p_rt_node_filesystem_metadata_ts_t2p_u_80ba904ba2"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_metadata_ts_nodeF_0164fe0a9f(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_metadata_ts_t2p_u_ac9e7f4f5d(state) -> str:
    "Generated function: fn_t2p_rt_node_filesystem_metadata_ts_t2p_u_ac9e7f4f5d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_metadata_ts_elect_ace5e77154(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_filesystem_metadata_ts_t2p_u_0f39d7dece(state):
    "Generated function: fn_t2p_rt_node_filesystem_metadata_ts_t2p_u_0f39d7dece"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_filesystem_metadata_ts_nodeF_af4bf34566(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
