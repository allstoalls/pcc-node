'use t2 static'
import { processVersionRows } from './node_process_versions.ts'
import { jsObjectPrototype } from './core.ts'
import { defineDataKey, jsAdmitSymbolKeys, jsWellKnownSymbol } from './core.ts'
import { jsKeyIs } from './core.ts'

import { type JsValue, type JsCall, jsUndefined, jsNumber, jsString, jsBoolean, jsGet, jsSet,
  jsHostObject, jsObjectNew, objectPrototype, jsCall, jsCallMember, jsArg, jsIsCallable,
  jsFunctionWithArity, jsNativeFunctionNew, defineData, defineAccessor, jsTruthy,
  jsToNumber, jsToInt32, jsToString, jsArrayNew, jsThrow, jsFault, jsTypeErrorClass,
  jsRangeErrorClass, jsStrictEqual, jsInstallRealmExit, jsRunHostSession, jsReleaseHostSession,
  jsDrainJobs, jsCheckEntryCompletion, jsSourceCallable } from './core.ts'
import { objectDefineProperty } from './core.ts'
import { hostProcessArguments } from './host_process.ts'
import { hostProcessWorkingDirectory, hostProcessPlatform, hostProcessMachine, hostProcessId, hostProcessExit, hostProcessFinishIo } from './host_process.ts'
import { jsNodeError, jsNodeReceived, jsNodeRangeReceived } from './node_errors.ts'
import { jsNodeEnvironment } from './node_environment.ts'
import { jsNodeNextTick } from './node_ticks.ts'
import { jsInstallNodeSession } from './node_session.ts'
import { jsNodeProcessStdout, jsNodeProcessStderr } from './node_net_socket.ts'
import { jsNodeForkChild } from './node_child_process.ts'
import { hostProcessEnvironment, hostProcessEnvironmentDelete } from './host_process.ts'
import { nodeStdoutGetterCallable, nodeStderrGetterCallable } from './node_child_process_metadata.ts'

interface Listener {
  event: string
  callback: JsValue
  wrapped: JsValue
  fired: boolean
}
interface ProcessState {
  value: JsValue
  exitCode: JsValue
  exiting: boolean
  listeners: Listener[]
}
const state: ProcessState = { value: { kind: 'undefined' }, exitCode: { kind: 'undefined' }, exiting: false, listeners: [] }

function codedTypeError(name: string, expected: string, value: JsValue): JsValue {
  return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE', `The "${name}" argument must be of type ${expected}. Received ${jsNodeReceived(value)}`))
}

function setCode(self: JsValue, args: JsValue[]): JsValue {
  let value = jsArg(args, 0)
  if (value.kind === 'null' || value.kind === 'undefined') {
    state.exitCode = jsUndefined()
    return jsUndefined()
  }
  if (value.kind === 'string' && value.value !== '') {
    const number = jsToNumber(value)
    if (number === number) value = jsNumber(number)
  }
  if (value.kind !== 'number') return codedTypeError('code', 'number', value)
  const code = value.value
  if (code !== code || code === 1 / 0 || code === -1 / 0 || code % 1 !== 0) {
    return jsThrow(jsNodeError(jsRangeErrorClass(), 'ERR_OUT_OF_RANGE', `The value of "code" is out of range. It must be an integer. Received ${jsNodeRangeReceived(code)}`))
  }
  if (code < -9007199254740991 || code > 9007199254740991) {
    return jsThrow(jsNodeError(jsRangeErrorClass(), 'ERR_OUT_OF_RANGE', `The value of "code" is out of range. It must be >= -9007199254740991 && <= 9007199254740991. Received ${jsNodeRangeReceived(code)}`))
  }
  state.exitCode = jsNumber(jsToInt32(value))
  return jsUndefined()
}

function getCode(self: JsValue, args: JsValue[]): JsValue { return state.exitCode }
function getExiting(self: JsValue, args: JsValue[]): JsValue { return jsBoolean(state.exiting) }
function setExiting(self: JsValue, args: JsValue[]): JsValue {
  state.exiting = jsTruthy(jsArg(args, 0))
  return jsUndefined()
}
function codeOrZero(): JsValue {
  const code = jsGet(state.value, 'exitCode')
  return jsTruthy(code) ? code : jsNumber(0)
}

function reallyExit(self: JsValue, args: JsValue[]): JsValue {
  const code = jsToInt32(jsArg(args, 0))
  jsReleaseHostSession()
  hostProcessFinishIo()
  hostProcessExit(code)
}

/** The original wrapper reads the public methods and fields each time;
 * aliases and user overrides keep their ordinary object semantics. */
function exit(self: JsValue, args: JsValue[]): JsValue {
  if (args.length !== 0) jsSet(state.value, 'exitCode', args[0])
  if (!jsTruthy(jsGet(state.value, '_exiting'))) {
    jsSet(state.value, '_exiting', jsBoolean(true))
    jsCallMember(jsGet(state.value, 'emit'), state.value, 'emit', [jsString('exit'), codeOrZero()])
  }
  jsCallMember(jsGet(state.value, 'reallyExit'), state.value, 'reallyExit', [codeOrZero()])
  return jsUndefined()
}

function cwd(self: JsValue, args: JsValue[]): JsValue { return jsString(hostProcessWorkingDirectory()) }

/** Ordinary Node wrapper functions are constructible, unlike the native
 * reallyExit binding. Reuse the common call/construct and prototype machinery. */
function ordinaryFunction(name: string, arity: number, call: JsCall): JsValue {
  const fn = jsNativeFunctionNew(name, arity, call, call)
  const prototype = jsObjectNew()
  if (fn.kind !== 'object' || prototype.kind !== 'object') return jsFault('t2p: missing Node wrapper function')
  defineData(fn.value, 'prototype', prototype, false, true, false)
  defineData(prototype.value, 'constructor', fn, false, true, true)
  return fn
}

function requireReceiver(self: JsValue): void {
  if (self !== state.value) jsFault('t2p: Node process event methods on another receiver are not translated yet')
}
function eventName(value: JsValue): string {
  if (value.kind === 'string') {
    const name = value.value
    if (name === 'exit' || name === 'beforeExit') return name
    // The parent channel emits these; without one they are ordinary, silent names.
    if (name === 'message' || name === 'disconnect' || name === 'internalMessage' || name === 'error' ||
        name === 'newListener' || name === 'removeListener') return name
  }
  jsFault('t2p: Node process events outside exit, beforeExit and the parent channel need the native signal/host event protocol')
  return ''
}
function listening(name: string): boolean {
  for (let i = 0; i < state.listeners.length; i++) if (state.listeners[i].event === name) return true
  return false
}
/** 'newListener' and 'removeListener' report a once wrapper's original listener. */
function announce(self: JsValue, kind: string, name: string, listener: JsValue): void {
  if (!listening(kind)) return
  const original = listenerProperty(listener)
  jsCallMember(jsGet(self, 'emit'), self, 'emit', [jsString(kind), jsString(name), jsTruthy(original) ? original : listener])
}
function validateListener(value: JsValue): void {
  if (!jsIsCallable(value)) codedTypeError('listener', 'function', value)
}
function listenerProperty(value: JsValue): JsValue {
  let current = value
  while (current.kind === 'object') {
    for (let i = 0; i < current.value.props.length; i++) {
      const property = current.value.props[i]
      if (jsKeyIs(property.key, 'listener')) {
        if (property.accessor) return jsFault('t2p: Node process listener metadata accessors are not translated yet')
        return jsGet(value, 'listener')
      }
    }
    current = jsObjectPrototype(current.value)
  }
  return jsGet(value, 'listener')
}
function removeAt(index: number): void {
  const next: Listener[] = []
  for (let i = 0; i < state.listeners.length; i++) if (i !== index) next.push(state.listeners[i])
  state.listeners = next
}
function add(self: JsValue, args: JsValue[], once: boolean, prepend: boolean): JsValue {
  requireReceiver(self)
  const listener = jsArg(args, 1)
  validateListener(listener)
  const name = eventName(jsArg(args, 0))
  const entry: Listener = { event: name, callback: listener, wrapped: listener, fired: false }
  if (once) {
    const wrapper = jsNativeFunctionNew('bound onceWrapper', 0, (receiver: JsValue, values: JsValue[]): JsValue => {
      if (entry.fired) return jsUndefined()
      jsCallMember(jsGet(state.value, 'removeListener'), state.value, 'removeListener', [jsString(name), entry.wrapped])
      entry.fired = true
      return jsCall(entry.callback, state.value, values)
    }, (receiver: JsValue, values: JsValue[]): JsValue => jsFault('t2p: constructing a Node once wrapper is not translated yet'))
    if (wrapper.kind === 'object') defineData(wrapper.value, 'listener', listener, true, true, true)
    entry.wrapped = wrapper
    // Node's once wrappers delegate through the live public registration method.
    // An override may intercept or throw; only the selected method adds listeners.
    const method = prepend ? 'prependListener' : 'on'
    jsCallMember(jsGet(self, method), self, 'this.' + method, [jsArg(args, 0), wrapper])
    return self
  }
  announce(self, 'newListener', name, listener)
  let count = 0
  for (let i = 0; i < state.listeners.length; i++) if (state.listeners[i].event === name) count++
  if (count >= 10) return jsFault('t2p: Node process listener-limit warnings are not translated yet')
  if (prepend) {
    const next: Listener[] = [entry]
    for (let i = 0; i < state.listeners.length; i++) next.push(state.listeners[i])
    state.listeners = next
  } else state.listeners.push(entry)
  return self
}
function on(self: JsValue, args: JsValue[]): JsValue { return add(self, args, false, false) }
function once(self: JsValue, args: JsValue[]): JsValue { return add(self, args, true, false) }
function prepend(self: JsValue, args: JsValue[]): JsValue { return add(self, args, false, true) }
function prependOnce(self: JsValue, args: JsValue[]): JsValue { return add(self, args, true, true) }
function remove(self: JsValue, args: JsValue[]): JsValue {
  requireReceiver(self)
  const listener = jsArg(args, 1)
  validateListener(listener)
  const name = eventName(jsArg(args, 0))
  for (let i = state.listeners.length - 1; i >= 0; i--) {
    const entry = state.listeners[i]
    if (entry.event === name && (entry.wrapped === listener || listenerProperty(entry.wrapped) === listener)) {
      removeAt(i)
      announce(self, 'removeListener', name, entry.wrapped)
      break
    }
  }
  return self
}
function removeEvery(self: JsValue, name: string): void {
  // LIFO order, each through the public method when 'removeListener' is observed.
  for (let i = state.listeners.length - 1; i >= 0; i--) if (i < state.listeners.length && state.listeners[i].event === name)
    jsCallMember(jsGet(self, 'removeListener'), self, 'removeListener', [jsString(name), state.listeners[i].wrapped])
}
function removeAll(self: JsValue, args: JsValue[]): JsValue {
  requireReceiver(self)
  if (args.length === 0) {
    if (listening('removeListener')) {
      const names: string[] = []
      for (let i = 0; i < state.listeners.length; i++) {
        let seen = state.listeners[i].event === 'removeListener'
        for (let j = 0; j < names.length; j++) if (names[j] === state.listeners[i].event) seen = true
        if (!seen) names.push(state.listeners[i].event)
      }
      for (let i = 0; i < names.length; i++) removeEvery(self, names[i])
    }
    state.listeners = []
  } else if (listening('removeListener') && eventName(args[0]) !== 'removeListener') removeEvery(self, eventName(args[0]))
  else {
    const name = eventName(args[0])
    const next: Listener[] = []
    for (let i = 0; i < state.listeners.length; i++) if (state.listeners[i].event !== name) next.push(state.listeners[i])
    state.listeners = next
  }
  return self
}
function emit(self: JsValue, args: JsValue[]): JsValue {
  requireReceiver(self)
  const name = eventName(jsArg(args, 0))
  const callbacks: JsValue[] = []
  const values: JsValue[] = []
  for (let i = 1; i < args.length; i++) values.push(args[i])
  for (let i = 0; i < state.listeners.length; i++) if (state.listeners[i].event === name) callbacks.push(state.listeners[i].wrapped)
  if (name === 'error' && callbacks.length === 0) {
    const error = jsArg(args, 1)
    if (error.kind === 'object' && error.value.internal.kind === 'error') return jsThrow(error)
    return jsFault('t2p: an unhandled process error event with another value needs its ERR_UNHANDLED_ERROR diagnostic')
  }
  for (let i = 0; i < callbacks.length; i++) jsCall(callbacks[i], self, values)
  return jsBoolean(callbacks.length !== 0)
}
function listeners(self: JsValue, args: JsValue[], raw: boolean): JsValue {
  requireReceiver(self)
  const name = eventName(jsArg(args, 0))
  const result: JsValue[] = []
  for (let i = 0; i < state.listeners.length; i++) if (state.listeners[i].event === name) {
    result.push(state.listeners[i].wrapped)
  }
  if (!raw) for (let i = 0; i < result.length; i++) {
    const listener = listenerProperty(result[i])
    // Node's single-listener slot uses truthiness; arrays unwrap callables only.
    if (result.length === 1 ? jsTruthy(listener) : jsIsCallable(listener)) result[i] = listener
  }
  return jsArrayNew(result)
}
function plainListeners(self: JsValue, args: JsValue[]): JsValue { return listeners(self, args, false) }
function rawListeners(self: JsValue, args: JsValue[]): JsValue { return listeners(self, args, true) }
function listenerCount(self: JsValue, args: JsValue[]): JsValue {
  requireReceiver(self)
  const name = eventName(jsArg(args, 0))
  const callback = jsArg(args, 1)
  // Node treats either nullish callback as an omitted identity filter.
  const unfiltered = callback.kind === 'undefined' || callback.kind === 'null'
  let count = 0
  for (let i = 0; i < state.listeners.length; i++) {
    const entry = state.listeners[i]
    if (entry.event === name && (unfiltered || entry.wrapped === callback || jsStrictEqual(listenerProperty(entry.wrapped), callback))) count++
  }
  return jsNumber(count)
}

function normalExit(): void {
  for (;;) {
    jsCallMember(jsGet(state.value, 'emit'), state.value, 'emit', [jsString('beforeExit'), codeOrZero()])
    if (!jsRunHostSession(false)) break
  }
  jsCheckEntryCompletion(true)
  // Native normal shutdown emits exit even when a replaced reallyExit let
  // an earlier public exit() return, or source code already set _exiting.
  state.exiting = true
  jsCallMember(jsGet(state.value, 'emit'), state.value, 'emit', [jsString('exit'), codeOrZero()])
  // Native normal exit returns through a V8 microtask checkpoint, without a
  // nextTick or host-loop restart. Explicit reallyExit never reaches this path.
  jsDrainJobs()
  jsReleaseHostSession()
  hostProcessFinishIo()
  const code = state.exitCode.kind === 'number' ? state.exitCode.value : 0
  hostProcessExit(code)
}

// Public Node spellings belong to the source runtime, not the portable query.
export function jsNodePlatform(): string {
  const platform = hostProcessPlatform()
  if (platform === 'linux') return 'linux'
  if (platform === 'macos') return 'darwin'
  if (platform === 'windows') return 'win32'
  jsFault('t2p: executing-provider platform has no admitted Node binding')
  return '' // Unreachable: the shared fault exits before any property is installed.
}

/** process.nextTick(callback, ...args) from internal/process/task_queues.js:
 * validateFunction, nothing once process._exiting, then the tick queue. */
function nextTick(self: JsValue, args: JsValue[]): JsValue {
  const callback = jsArg(args, 0)
  if (!jsIsCallable(callback)) return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE', 'The "callback" argument must be of type function. Received ' + jsNodeReceived(callback)))
  if (state.exiting) return jsUndefined()
  const rest: JsValue[] = []
  for (let i = 1; i < args.length; i++) rest.push(args[i])
  jsInstallNodeSession()
  jsNodeNextTick((): void => { jsCall(callback, jsUndefined(), rest) })
  return jsUndefined()
}

/** process.argv: the user's arguments start at index 2. A translated program has
 * neither a Node executable nor a script file, so reading those two is a boundary. */
function commandLine(): JsValue {
  const result = jsArrayNew([])
  const names = ['process.argv[0] (the Node executable)', 'process.argv[1] (the script file)']
  for (let i = 0; i < names.length; i++) {
    const name = names[i], descriptor = jsObjectNew()
    jsSet(descriptor, 'get', jsFunctionWithArity('get', 0, (self: JsValue, args: JsValue[]): JsValue => jsFault('t2p: ' + name + ' has no translated equivalent')))
    jsSet(descriptor, 'enumerable', jsBoolean(true))
    jsSet(descriptor, 'configurable', jsBoolean(true))
    objectDefineProperty(jsUndefined(), [result, jsString(i === 0 ? '0' : '1'), descriptor])
  }
  const given = hostProcessArguments()
  for (let i = 0; i < given.length; i++) jsCall(jsGet(result, 'push'), result, [jsString(given[i])])
  return result
}
export function jsNodeProcess(): JsValue {
  if (state.value.kind !== 'undefined') return state.value
  const platform = jsNodePlatform()
  const methods: string[] = ['on', 'addListener', 'once', 'prependListener', 'prependOnceListener', 'removeListener', 'off', 'removeAllListeners', 'emit', 'listeners', 'rawListeners', 'listenerCount', 'toString', 'valueOf', 'hasOwnProperty', 'propertyIsEnumerable']
  const keys: string[] = ['exit', 'reallyExit', 'exitCode', '_exiting', 'cwd', 'pid', 'env', 'argv', 'platform', 'arch', 'nextTick', 'noAsar', 'pkg', 'type',
    'channel', 'send', '_send', 'connected', 'disconnect', '_disconnect', '_channel', '_handleQueue', '_pendingMessage']
  for (let i = 0; i < methods.length; i++) keys.push(methods[i])
  // platform is known absent on these prototypes, including after deletion
  // of the configurable own data property. Other unknown keys still fault.
  const prototypeKeys: string[] = ['platform','arch','noAsar','pkg','type','versions','channel','send','_send','connected','disconnect','_disconnect','_channel','_handleQueue','_pendingMessage']
  for (let i = 0; i < methods.length; i++) prototypeKeys.push(methods[i])
  const events = jsHostObject({ kind: 'object', value: objectPrototype }, 'Node EventEmitter.prototype', prototypeKeys, false)
  const prototype = jsHostObject(events, 'Node process.prototype', prototypeKeys, false)
  const process = jsHostObject(prototype, 'Node process', keys, false)
  if (events.kind !== 'object' || process.kind !== 'object') return jsFault('t2p: missing Node process object')
  jsAdmitSymbolKeys(events, [jsWellKnownSymbol('toPrimitive'), jsWellKnownSymbol('toStringTag')])
  jsAdmitSymbolKeys(prototype, [jsWellKnownSymbol('toPrimitive'), jsWellKnownSymbol('toStringTag')])
  jsAdmitSymbolKeys(process, [jsWellKnownSymbol('toPrimitive'), jsWellKnownSymbol('toStringTag')])
  state.value = process
  defineData(process.value, 'env', jsNodeEnvironment(), true, true, true)
  defineData(process.value, 'argv', commandLine(), true, true, true)
  process.value.builtinTag = 'process'
  defineDataKey(process.value, jsWellKnownSymbol('toStringTag'), jsString('process'), false, true, false)
  const addListener = ordinaryFunction('addListener', 2, on)
  const removeListener = ordinaryFunction('removeListener', 2, remove)
  defineData(events.value, 'on', addListener, true, true, true)
  defineData(events.value, 'addListener', addListener, true, true, true)
  defineData(events.value, 'once', ordinaryFunction('once', 2, once), true, true, true)
  defineData(events.value, 'prependListener', ordinaryFunction('prependListener', 2, prepend), true, true, true)
  defineData(events.value, 'prependOnceListener', ordinaryFunction('prependOnceListener', 2, prependOnce), true, true, true)
  defineData(events.value, 'removeListener', removeListener, true, true, true)
  defineData(events.value, 'off', removeListener, true, true, true)
  defineData(events.value, 'removeAllListeners', ordinaryFunction('removeAllListeners', 1, removeAll), true, true, true)
  defineData(events.value, 'emit', ordinaryFunction('emit', 1, emit), true, true, true)
  defineData(events.value, 'listeners', ordinaryFunction('listeners', 1, plainListeners), true, true, true)
  defineData(events.value, 'rawListeners', ordinaryFunction('rawListeners', 1, rawListeners), true, true, true)
  defineData(events.value, 'listenerCount', ordinaryFunction('listenerCount', 2, listenerCount), true, true, true)
  defineData(process.value, 'exit', ordinaryFunction('exit', 1, exit), true, true, true)
  defineData(process.value, 'reallyExit', jsFunctionWithArity('reallyExit', 0, reallyExit), true, true, true)
  defineData(process.value, 'cwd', ordinaryFunction('wrappedCwd', 0, cwd), true, true, true)
  defineData(process.value, 'nextTick', ordinaryFunction('nextTick', 1, nextTick), true, true, true)
  defineData(process.value, 'pid', jsNumber(hostProcessId()), true, false, true)
  defineData(process.value, 'platform', jsString(platform), true, false, true)
  defineData(process.value, 'arch', jsString(hostProcessMachine() === 'arm64' ? 'arm64' : 'x64'), true, false, true)
  defineAccessor(process.value, 'exitCode', jsFunctionWithArity('get', 0, getCode), jsFunctionWithArity('set', 1, setCode), true)
  // exitCode is the nonconfigurable public view of the native signed32 slot.
  for (let i = 0; i < process.value.props.length; i++) if (jsKeyIs(process.value.props[i].key, 'exitCode')) process.value.props[i].configurable = false
  defineAccessor(process.value, '_exiting', jsFunctionWithArity('get', 0, getExiting), jsFunctionWithArity('set', 1, setExiting), true)
  jsInstallRealmExit(normalExit)
  return process
}

// Once initialized, deletion/redefinition by the application remains visible
// through the global and both CommonJS spellings.
let versionsInstalled = false
export function jsElectronNodeProcess(): JsValue {
  const process = jsNodeProcess()
  if (versionsInstalled) return process
  const versions = jsObjectNew()
  if (versions.kind !== 'object' || process.kind !== 'object' || process.value.internal.kind !== 'host_object') return jsFault('t2p: missing Electron process.versions receiver')
  for (let i = 0; i < processVersionRows.length; i++) {
    const row = processVersionRows[i]
    defineData(versions.value, row.key, jsString(row.value), row.enumerable, row.writable, row.configurable)
  }
  process.value.internal.keys.push('versions')
  defineData(process.value, 'versions', versions, true, false, true)
  // is_main_thread.js defineStream('stdout', getStdout): a lazy, configurable getter.
  process.value.internal.keys.push('stdout')
  const getter = nodeStdoutGetterCallable
  defineAccessor(process.value, 'stdout', jsSourceCallable(getter.name, getter.length, getter.text, false, true,
    (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => jsNodeProcessStdout()), jsUndefined(), true)
  process.value.internal.keys.push('stderr')
  const errorGetter = nodeStderrGetterCallable
  defineAccessor(process.value, 'stderr', jsSourceCallable(errorGetter.name, errorGetter.length, errorGetter.text, false, true,
    (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => jsNodeProcessStderr()), jsUndefined(), true)
  versionsInstalled = true
  joinParentChannel(process)
  return process
}
/** pre_execution.js setupChildProcessIpcChannel: the variables never reach children. */
function joinParentChannel(process: JsValue): void {
  const channel = hostProcessEnvironment('NODE_CHANNEL_FD')
  if (!channel.present || channel.value === '') return
  hostProcessEnvironmentDelete('NODE_CHANNEL_FD')
  const mode = hostProcessEnvironment('NODE_CHANNEL_SERIALIZATION_MODE')
  hostProcessEnvironmentDelete('NODE_CHANNEL_SERIALIZATION_MODE')
  if (mode.present && mode.value !== '' && mode.value !== 'json') { jsFault('t2p: advanced IPC serialization is not translated yet'); return }
  const fd = jsToNumber(jsString(channel.value))
  if (fd !== fd || fd < 0 || fd % 1 !== 0) { jsFault('t2p: NODE_CHANNEL_FD is not a descriptor number'); return }
  jsNodeForkChild(process, fd)
}
