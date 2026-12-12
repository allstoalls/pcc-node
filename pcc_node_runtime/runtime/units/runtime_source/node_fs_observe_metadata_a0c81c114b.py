# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635356636363733356636663632373336353732373636353566366436353734363136343631373436313566373437335f733436373334663632373336353732373636353634346436353734363836663634356633373339"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4):
        self._fields = [field0, field1, field2, field3, field4]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(1)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(2)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(3)

    @property
    def _slot_constructible_6c7ee916d3(self):
        return self._cell(4)

def fn_t2p_rt_node_fs_observe_metadata_ts_nodeF_3c8622280d(state):
    "Generated function: fn_t2p_rt_node_fs_observe_metadata_ts_nodeF_3c8622280d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("existsSync", "existsSync", 1.0, "function existsSync(path) {\n  try {\n    path = getValidatedPath(path);\n  } catch {\n    return false;\n  }\n\n  return binding.existsSync(path);\n}", True)
                                local_t2p_l46031_5e90b06718_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l46031_5e90b06718_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("fsyncSync", "fsyncSync", 1.0, "function fsyncSync(fd) {\n  if (permission.isEnabled()) {\n    throw new ERR_ACCESS_DENIED('fsync API is disabled when Permission Model is enabled.');\n  }\n  binding.fsync(fd);\n}", True)
                                local_t2p_l46032_2d1fdc1bd4_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l46032_2d1fdc1bd4_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("unlinkSync", "unlinkSync", 1.0, "function unlinkSync(path) {\n  binding.unlink(getValidatedPath(path));\n}", True)
                                local_t2p_l46033_812566a972_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l46033_812566a972_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("mkdirSync", "mkdirSync", 2.0, "function mkdirSync(path, options) {\n  let mode = 0o777;\n  let recursive = false;\n  if (typeof options === 'number' || typeof options === 'string') {\n    mode = parseFileMode(options, 'mode');\n  } else if (options) {\n    if (options.recursive !== undefined) {\n      recursive = options.recursive;\n      validateBoolean(recursive, 'options.recursive');\n    }\n    if (options.mode !== undefined) {\n      mode = parseFileMode(options.mode, 'options.mode');\n    }\n  }\n\n  const result = binding.mkdir(\n    getValidatedPath(path),\n    mode,\n    recursive,\n  );\n\n  if (recursive) {\n    return result;\n  }\n}", True)
                                local_t2p_l46034_79290a9f96_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l46034_79290a9f96_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("writeSync", "writeSync", 5.0, "function writeSync(fd, buffer, offsetOrOptions, length, position) {\n  const ctx = {};\n  let result;\n\n  let offset = offsetOrOptions;\n  if (isArrayBufferView(buffer)) {\n    if (typeof offset === 'object') {\n      ({\n        offset = 0,\n        length = buffer.byteLength - offset,\n        position = null,\n      } = offsetOrOptions ?? kEmptyObject);\n    }\n    if (position === undefined)\n      position = null;\n    if (offset == null) {\n      offset = 0;\n    } else {\n      validateInteger(offset, 'offset', 0);\n    }\n    if (typeof length !== 'number')\n      length = buffer.byteLength - offset;\n    validateOffsetLengthWrite(offset, length, buffer.byteLength);\n    result = binding.writeBuffer(fd, buffer, offset, length, position,\n                                 undefined, ctx);\n  } else {\n    validateStringAfterArrayBufferView(buffer, 'buffer');\n    validateEncoding(buffer, length);\n\n    if (offset === undefined)\n      offset = null;\n    result = binding.writeString(fd, buffer, offset, length,\n                                 undefined, ctx);\n  }\n  handleErrorFromBinding(ctx);\n  return result;\n}", True)
                                local_t2p_l46035_105666bd0b_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l46035_105666bd0b_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("writeFileSync", "writeFileSync", 3.0, "function writeFileSync(path, data, options) {\n  options = getOptions(options, {\n    encoding: 'utf8',\n    mode: 0o666,\n    flag: 'w',\n    flush: false,\n  });\n\n  const flush = options.flush ?? false;\n\n  validateBoolean(flush, 'options.flush');\n\n  const flag = options.flag || 'w';\n\n  // C++ fast path for string data and UTF8 encoding\n  if (typeof data === 'string' && (options.encoding === 'utf8' || options.encoding === 'utf-8')) {\n    if (!isInt32(path)) {\n      path = getValidatedPath(path);\n    }\n\n    return binding.writeFileUtf8(\n      path,\n      data,\n      stringToFlags(flag),\n      parseFileMode(options.mode, 'mode', 0o666),\n    );\n  }\n\n  if (!isArrayBufferView(data)) {\n    validateStringAfterArrayBufferView(data, 'data');\n    data = Buffer.from(data, options.encoding || 'utf8');\n  }\n\n  const isUserFd = isFd(path); // File descriptor ownership\n  const fd = isUserFd ? path : fs.openSync(path, flag, options.mode);\n\n  let offset = 0;\n  let length = data.byteLength;\n  try {\n    while (length > 0) {\n      const written = fs.writeSync(fd, data, offset, length);\n      offset += written;\n      length -= written;\n    }\n\n    if (flush) {\n      fs.fsyncSync(fd);\n    }\n  } finally {\n    if (!isUserFd) fs.closeSync(fd);\n  }\n}", True)
                                local_t2p_l46036_afb81d99cd_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l46036_afb81d99cd_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("readFileSync", "readFileSync", 2.0, "function readFileSync(path, options) {\n  options = getOptions(options, { flag: 'r' });\n\n  if (options.encoding === 'utf8' || options.encoding === 'utf-8') {\n    if (!isInt32(path)) {\n      path = getValidatedPath(path);\n    }\n    return binding.readFileUtf8(path, stringToFlags(options.flag));\n  }\n\n  const isUserFd = isFd(path); // File descriptor ownership\n  const fd = isUserFd ? path : fs.openSync(path, options.flag, 0o666);\n\n  const stats = tryStatSync(fd, isUserFd);\n  const size = isFileType(stats, S_IFREG) ? stats[8] : 0;\n  let pos = 0;\n  let buffer; // Single buffer with file data\n  let buffers; // List for when size is unknown\n\n  if (size === 0) {\n    buffers = [];\n  } else {\n    buffer = tryCreateBuffer(size, fd, isUserFd);\n  }\n\n  let bytesRead;\n\n  if (size !== 0) {\n    do {\n      bytesRead = tryReadSync(fd, isUserFd, buffer, pos, size - pos);\n      pos += bytesRead;\n    } while (bytesRead !== 0 && pos < size);\n  } else {\n    do {\n      // The kernel lies about many files.\n      // Go ahead and try to read some bytes.\n      buffer = Buffer.allocUnsafe(8192);\n      bytesRead = tryReadSync(fd, isUserFd, buffer, 0, 8192);\n      if (bytesRead !== 0) {\n        ArrayPrototypePush(buffers, buffer.slice(0, bytesRead));\n      }\n      pos += bytesRead;\n    } while (bytesRead !== 0);\n  }\n\n  if (!isUserFd)\n    fs.closeSync(fd);\n\n  if (size === 0) {\n    // Data was collected into the buffers list.\n    buffer = Buffer.concat(buffers, pos);\n  } else if (pos < size) {\n    buffer = buffer.slice(0, pos);\n  }\n\n  if (options.encoding) buffer = buffer.toString(options.encoding);\n  return buffer;\n}", True)
                                local_t2p_l46037_6cc3cc477c_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l46037_6cc3cc477c_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("lstatSync", "lstatSync", 1.0, "function lstatSync(path, options = { bigint: false, throwIfNoEntry: true }) {\n  path = getValidatedPath(path);\n  if (permission.isEnabled() && !permission.has('fs.read', path)) {\n    const resource = BufferIsBuffer(path) ? BufferToString(path) : path;\n    throw new ERR_ACCESS_DENIED('Access to this API has been restricted', 'FileSystemRead', resource);\n  }\n  const stats = binding.lstat(\n    path,\n    options.bigint,\n    undefined,\n    options.throwIfNoEntry,\n  );\n\n  if (stats === undefined) {\n    return;\n  }\n  return getStatsFromBinding(stats);\n}", True)
                                local_t2p_l46038_426ee11d0b_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l46038_426ee11d0b_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("realpathSync", "realpathSync", 2.0, "function realpathSync(p, options) {\n  options = getOptions(options);\n  p = toPathIfFileURL(p);\n  if (typeof p !== 'string') {\n    p += '';\n  }\n  validatePath(p);\n  p = pathModule.resolve(p);\n\n  const cache = options[realpathCacheKey];\n  const maybeCachedResult = cache?.get(p);\n  if (maybeCachedResult) {\n    return maybeCachedResult;\n  }\n\n  const seenLinks = new SafeMap();\n  const knownHard = new SafeSet();\n  const original = p;\n\n  // Current character position in p\n  let pos;\n  // The partial path so far, including a trailing slash if any\n  let current;\n  // The partial path without a trailing slash (except when pointing at a root)\n  let base;\n  // The partial path scanned in the previous round, with slash\n  let previous;\n\n  // Skip over roots\n  current = base = splitRoot(p);\n  pos = current.length;\n\n  // On windows, check that the root exists. On unix there is no need.\n  if (isWindows) {\n    const out = binding.lstat(base, false, undefined, true /* throwIfNoEntry */);\n    if (out === undefined) {\n      return;\n    }\n    knownHard.add(base);\n  }\n\n  // Walk down the path, swapping out linked path parts for their real\n  // values\n  // NB: p.length changes.\n  while (pos < p.length) {\n    // find the next part\n    const result = nextPart(p, pos);\n    previous = current;\n    if (result === -1) {\n      const last = StringPrototypeSlice(p, pos);\n      current += last;\n      base = previous + last;\n      pos = p.length;\n    } else {\n      current += StringPrototypeSlice(p, pos, result + 1);\n      base = previous + StringPrototypeSlice(p, pos, result);\n      pos = result + 1;\n    }\n\n    // Continue if not a symlink, break if a pipe/socket\n    if (knownHard.has(base) || cache?.get(base) === base) {\n      if (isFileType(statValues, S_IFIFO) ||\n          isFileType(statValues, S_IFSOCK)) {\n        break;\n      }\n      continue;\n    }\n\n    let resolvedLink;\n    const maybeCachedResolved = cache?.get(base);\n    if (maybeCachedResolved) {\n      resolvedLink = maybeCachedResolved;\n    } else {\n      // Use stats array directly to avoid creating an fs.Stats instance just\n      // for our internal use.\n\n      const stats = binding.lstat(base, true, undefined, true /* throwIfNoEntry */);\n      if (stats === undefined) {\n        return;\n      }\n\n      if (!isFileType(stats, S_IFLNK)) {\n        knownHard.add(base);\n        cache?.set(base, base);\n        continue;\n      }\n\n      // Read the link if it wasn't read before\n      // dev/ino always return 0 on windows, so skip the check.\n      let linkTarget = null;\n      let id;\n      if (!isWindows) {\n        const dev = BigIntPrototypeToString(stats[0], 32);\n        const ino = BigIntPrototypeToString(stats[7], 32);\n        id = `${dev}:${ino}`;\n        if (seenLinks.has(id)) {\n          linkTarget = seenLinks.get(id);\n        }\n      }\n      if (linkTarget === null) {\n        binding.stat(base, false, undefined, true);\n        linkTarget = binding.readlink(base, undefined);\n      }\n      resolvedLink = pathModule.resolve(previous, linkTarget);\n\n      cache?.set(base, resolvedLink);\n      if (!isWindows) seenLinks.set(id, linkTarget);\n    }\n\n    // Resolve the link, then start over\n    p = pathModule.resolve(resolvedLink, StringPrototypeSlice(p, pos));\n\n    // Skip over roots\n    current = base = splitRoot(p);\n    pos = current.length;\n\n    // On windows, check that the root exists. On unix there is no need.\n    if (isWindows && !knownHard.has(base)) {\n      const out = binding.lstat(base, false, undefined, true /* throwIfNoEntry */);\n      if (out === undefined) {\n        return;\n      }\n      knownHard.add(base);\n    }\n  }\n\n  cache?.set(original, p);\n  return encodeRealpathResult(p, options);\n}", True)
                                local_t2p_l46039_e18a5009e6_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l46039_e18a5009e6_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45], 9))
                        local_t2p_l46040_4e73ce943a_46 = _roots.bind(_Cell(value_46))
                    value_48 = _roots.keep(local_t2p_l46040_4e73ce943a_46)
                    value_49 = _roots.keep(value_48)
                _roots.operands[0].append(value_49)
                return value_49
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_observe_metadata_ts_elect_1d426be612(state):
    "Generated function: fn_t2p_rt_node_fs_observe_metadata_ts_elect_1d426be612"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("existsSync", "", 1.0, "t=>{let e;try{e=splitPath(t)}catch{return!1}if(!e.isAsar)return w(t);const{asarPath:r,filePath:s}=e,n=getOrCreateArchive(r);return!!n&&!1!==n.stat(s)}", False)
                                local_t2p_l46041_4a4d4f23c8_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l46041_4a4d4f23c8_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("fsyncSync", "fsyncSync", 1.0, "function fsyncSync(fd) {\n  if (permission.isEnabled()) {\n    throw new ERR_ACCESS_DENIED('fsync API is disabled when Permission Model is enabled.');\n  }\n  binding.fsync(fd);\n}", True)
                                local_t2p_l46042_57b725b904_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l46042_57b725b904_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("unlinkSync", "unlinkSync", 1.0, "function unlinkSync(path) {\n  binding.unlink(getValidatedPath(path));\n}", True)
                                local_t2p_l46043_49ab1069c6_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l46043_49ab1069c6_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("mkdirSync", "mkdirSync", 2.0, "function mkdirSync(path, options) {\n  let mode = 0o777;\n  let recursive = false;\n  if (typeof options === 'number' || typeof options === 'string') {\n    mode = parseFileMode(options, 'mode');\n  } else if (options) {\n    if (options.recursive !== undefined) {\n      recursive = options.recursive;\n      validateBoolean(recursive, 'options.recursive');\n    }\n    if (options.mode !== undefined) {\n      mode = parseFileMode(options.mode, 'options.mode');\n    }\n  }\n\n  const result = binding.mkdir(\n    getValidatedPath(path),\n    mode,\n    recursive,\n  );\n\n  if (recursive) {\n    return result;\n  }\n}", True)
                                local_t2p_l46044_e0703f03d3_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l46044_e0703f03d3_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("writeSync", "writeSync", 5.0, "function writeSync(fd, buffer, offsetOrOptions, length, position) {\n  const ctx = {};\n  let result;\n\n  let offset = offsetOrOptions;\n  if (isArrayBufferView(buffer)) {\n    if (typeof offset === 'object') {\n      ({\n        offset = 0,\n        length = buffer.byteLength - offset,\n        position = null,\n      } = offsetOrOptions ?? kEmptyObject);\n    }\n    if (position === undefined)\n      position = null;\n    if (offset == null) {\n      offset = 0;\n    } else {\n      validateInteger(offset, 'offset', 0);\n    }\n    if (typeof length !== 'number')\n      length = buffer.byteLength - offset;\n    validateOffsetLengthWrite(offset, length, buffer.byteLength);\n    result = binding.writeBuffer(fd, buffer, offset, length, position,\n                                 undefined, ctx);\n  } else {\n    validateStringAfterArrayBufferView(buffer, 'buffer');\n    validateEncoding(buffer, length);\n\n    if (offset === undefined)\n      offset = null;\n    result = binding.writeString(fd, buffer, offset, length,\n                                 undefined, ctx);\n  }\n  handleErrorFromBinding(ctx);\n  return result;\n}", True)
                                local_t2p_l46045_e5d84e6cf1_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l46045_e5d84e6cf1_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("writeFileSync", "writeFileSync", 3.0, "function writeFileSync(path, data, options) {\n  options = getOptions(options, {\n    encoding: 'utf8',\n    mode: 0o666,\n    flag: 'w',\n    flush: false,\n  });\n\n  const flush = options.flush ?? false;\n\n  validateBoolean(flush, 'options.flush');\n\n  const flag = options.flag || 'w';\n\n  // C++ fast path for string data and UTF8 encoding\n  if (typeof data === 'string' && (options.encoding === 'utf8' || options.encoding === 'utf-8')) {\n    if (!isInt32(path)) {\n      path = getValidatedPath(path);\n    }\n\n    return binding.writeFileUtf8(\n      path,\n      data,\n      stringToFlags(flag),\n      parseFileMode(options.mode, 'mode', 0o666),\n    );\n  }\n\n  if (!isArrayBufferView(data)) {\n    validateStringAfterArrayBufferView(data, 'data');\n    data = Buffer.from(data, options.encoding || 'utf8');\n  }\n\n  const isUserFd = isFd(path); // File descriptor ownership\n  const fd = isUserFd ? path : fs.openSync(path, flag, options.mode);\n\n  let offset = 0;\n  let length = data.byteLength;\n  try {\n    while (length > 0) {\n      const written = fs.writeSync(fd, data, offset, length);\n      offset += written;\n      length -= written;\n    }\n\n    if (flush) {\n      fs.fsyncSync(fd);\n    }\n  } finally {\n    if (!isUserFd) fs.closeSync(fd);\n  }\n}", True)
                                local_t2p_l46046_067e086f71_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l46046_067e086f71_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("readFileSync", "", 2.0, "function(t,e){const r=splitPath(t);return r.isAsar?readFileFromArchiveSync(r,e):T.apply(this,arguments)}", True)
                                local_t2p_l46047_0e9847aed6_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l46047_0e9847aed6_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("lstatSync", "", 2.0, "(t,e)=>{const r=splitPath(t);if(!r.isAsar)return o(t,e);const{asarPath:s,filePath:n}=r,i=getOrCreateArchive(s);if(!i){if(shouldThrowStatError(e))throw createError(\"INVALID_ARCHIVE\",{asarPath:s});return null}const a=i.stat(n);if(!a){if(shouldThrowStatError(e))throw createError(\"NOT_FOUND\",{asarPath:s,filePath:n});return null}return asarStatsToFsStats(a,e)}", False)
                                local_t2p_l46048_319fc9dc4d_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l46048_319fc9dc4d_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_node_fs_observe_metadata_ts_FsObs_ad07d37ca2("realpathSync", "", 2.0, "function(r,s){const n=splitPath(r);if(!n.isAsar)return t.apply(this,arguments);const{asarPath:a,filePath:o}=n,c=getOrCreateArchive(a);if(!c)throw createError(\"INVALID_ARCHIVE\",{asarPath:a});const l=c.realpath(o);if(!1===l)throw createError(\"NOT_FOUND\",{asarPath:a,filePath:o});let u=e.get(a);return void 0===u&&(u=String(t(a)),e.set(a,u)),encodeRealpathResult(i.join(u,l),s)}", True)
                                local_t2p_l46049_f8266e0c48_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l46049_f8266e0c48_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45], 9))
                        local_t2p_l46050_970f1a8674_46 = _roots.bind(_Cell(value_46))
                    value_48 = _roots.keep(local_t2p_l46050_970f1a8674_46)
                    value_49 = _roots.keep(value_48)
                _roots.operands[0].append(value_49)
                return value_49
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_observe_metadata_ts_t2p_u_63d950585f(state):
    "Generated function: fn_t2p_rt_node_fs_observe_metadata_ts_t2p_u_63d950585f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_observe_metadata_ts_nodeF_3c8622280d(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node_fs_observe_metadata_ts_t2p_u_0e54412859(state):
    "Generated function: fn_t2p_rt_node_fs_observe_metadata_ts_t2p_u_0e54412859"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_rt_node_fs_observe_metadata_ts_elect_1d426be612(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
