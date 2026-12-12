'use t2 static'
// CommonJS node:console and the Electron backend global share one object.
import {type JsValue, type JsObject, jsUndefined, jsArg, jsBoolean, jsString, jsGet, jsGetProperty,
  jsConstruct, jsIsCallable, jsTruthy, jsThrow, jsFault, jsTypeErrorClass, jsAdmitSymbolKeys,
  jsCall, jsCallMethod, jsObjectNew, jsSetMode, jsArrayNew, jsIsArray, jsArrayLength, jsGetIndex, jsSameValue, jsNumber, jsToString, ownKeys, functionBind, jsRangeErrorClass, jsToNumber, jsSymbolDescribed, jsWellKnownSymbol, jsSourceCallable, defineData, defineDataKey} from './core.ts'
import {jsNodeError, jsNodeReceived} from './node_errors.ts'
import {jsCreateNodeConsole, jsDefaultConsoleInspectOptions, jsConsoleFormat, inspectPrimitive} from './console.ts'
import {jsConsoleTable} from './console_table.ts'
import {hostProcessEnvironment} from './host_process.ts'
import {consoleNoop, consoleWriteError, consoleConstructorText, consoleHasInstanceText, consoleMethods} from './node_console_metadata.ts'

const isConsole = jsSymbolDescribed('kIsConsole')
const counts = jsSymbolDescribed('counts')
const colorMode = jsSymbolDescribed('kColorMode')
const groupWidth = jsSymbolDescribed('kGroupIndentWidth')
const groupIndent = jsSymbolDescribed('kGroupIndentationString')
const useStdout = jsSymbolDescribed('kUseStdout')
const useStderr = jsSymbolDescribed('kUseStderr')
const hooks: JsValue = jsObjectNew()
const plainInspectOptions = jsObjectNew()
const colorInspectOptions = jsObjectNew()
jsSetMode(colorInspectOptions, 'colors', jsBoolean(true), true)
interface StreamOptions { out: JsValue; err: JsValue; value: JsValue }
declare function weakMapNewIntrinsic<K extends object,V>(): WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>, key:K, value:V):void
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>, key:K, fallback:V):V
const optionsByInstance = weakMapNewIntrinsic<JsObject,StreamOptions>()
const noOptions: StreamOptions = {out:jsUndefined(), err:jsUndefined(), value:jsUndefined()}
const noop = jsSourceCallable(consoleNoop.name, 0, consoleNoop.text, consoleNoop.constructible, true,
  (callee:JsValue, target:JsValue, self:JsValue, args:JsValue[]):JsValue => jsUndefined())
let moduleValue: JsValue = jsUndefined()

function requireWritable(stream: JsValue, name: string): void {
  if (!jsTruthy(stream) || !jsIsCallable(jsGet(stream, 'write')))
    jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_CONSOLE_WRITABLE_STREAM', 'Console expects a writable stream instance for ' + name))
}

function hook(self: JsValue, name: string, args: JsValue[]): JsValue {
  return jsCall(jsGetProperty(self, jsGet(hooks, name)), self, args)
}

function errorHandler(self: JsValue, streamName: string): JsValue {
  return jsSourceCallable(consoleWriteError.name, 1, consoleWriteError.text, false, true,
    (callee:JsValue, target:JsValue, receiver:JsValue, args:JsValue[]):JsValue => {
      const stream = jsGet(self, streamName)
      if (jsArg(args, 0).kind !== 'null' && !jsTruthy(jsGet(jsGet(stream, '_writableState'), 'errorEmitted'))) {
        const count = jsCallMethod(stream, 'listenerCount', [jsString('error')])
        if (count.kind === 'number' && count.value === 0) jsCallMethod(stream, 'once', [jsString('error'), noop])
      }
      return jsUndefined()
    })
}

function opaqueMap(self: JsObject, key: JsValue): void {
  self.props.push({key, value:jsUndefined(), getter:jsUndefined(), setter:jsUndefined(),
    accessor:false, writable:true, enumerable:false, configurable:true, unimplemented:'Console private SafeMap'})
}

function methodCall(name: string, self: JsValue, args: JsValue[]): JsValue {
  if (name === 'table') return jsConsoleTable(self, jsArg(args, 0), jsArg(args, 1),
    (): JsValue => hook(self, 'kGetInspectOptions', [jsGet(self, '_stdout')]))
  if (name === 'log' || name === 'info' || name === 'debug' || name === 'warn' || name === 'error') {
    const out = name !== 'warn' && name !== 'error'
    const writer = jsGetProperty(self, jsGet(hooks, 'kWriteToConsole'))
    const text = hook(self, out ? 'kFormatForStdout' : 'kFormatForStderr', [jsArrayNew(args)])
    jsCall(writer, self, [out ? useStdout : useStderr, text])
    return jsUndefined()
  }
  if (name === 'kBindStreamsEager' && self.kind === 'object') {
    defineData(self.value, '_stdout', jsArg(args, 0), false, true, true)
    defineData(self.value, '_stderr', jsArg(args, 1), false, true, true)
    return jsUndefined()
  }
  if (name === 'kBindProperties' && self.kind === 'object') {
    defineData(self.value, '_stdoutErrorHandler', errorHandler(self, '_stdout'), false, true, true)
    defineData(self.value, '_stderrErrorHandler', errorHandler(self, '_stderr'), false, true, true)
    defineData(self.value, '_ignoreErrors', jsBoolean(jsTruthy(jsArg(args, 0))), false, true, true)
    opaqueMap(self.value, jsString('_times'))
    opaqueMap(self.value, counts)
    defineDataKey(self.value, colorMode, jsArg(args, 1), false, true, true)
    defineDataKey(self.value, isConsole, jsBoolean(true), false, true, true)
    const width = jsArg(args, 2)
    defineDataKey(self.value, groupWidth, width.kind === 'undefined' ? jsNumber(2) : width, false, true, true)
    defineDataKey(self.value, groupIndent, jsString(''), false, true, true)
    defineDataKey(self.value, jsWellKnownSymbol('toStringTag'), jsString('console'), false, false, true)
    return jsUndefined()
  }
  if (name === 'kGetInspectOptions') return getInspectOptions(self, jsArg(args, 0))
  if (name === 'kFormatForStdout' || name === 'kFormatForStderr') {
    const list = jsArg(args, 0)
    if (!jsIsArray(list)) return jsFault('t2p: Console formatting expects its argument list')
    const size = jsArrayLength(list)
    if (size === 1) {
      const first = jsGetIndex(list, 0)
      if (first.kind === 'string') return first
    }
    const options = hook(self, 'kGetInspectOptions', [jsGet(self, name === 'kFormatForStdout' ? '_stdout' : '_stderr')])
    if (jsTruthy(jsGet(options, 'colors'))) return jsFault('t2p: Console formatted arguments need Node color styles')
    const values: JsValue[] = []
    for (let i = 0; i < size; i++) {
      const value = jsGetIndex(list, i)
      if (value.kind === 'object') return jsFault('t2p: Console formatted objects need Node inspection')
      values.push(value)
    }
    return jsString(jsConsoleFormat(values))
  }
  if (name === 'kWriteToConsole') return write(self, jsSameValue(jsArg(args, 0), useStdout), jsArg(args, 1))
  return jsFault('t2p: Console.prototype.' + name + ' needs its Node console operation')
}

function getInspectOptions(self: JsValue, stream: JsValue): JsValue {
  let color = jsGetProperty(self, colorMode)
  if (color.kind === 'string' && color.value === 'auto') {
    if (hostProcessEnvironment('FORCE_COLOR').present) return jsFault('t2p: Console colors need the forced terminal depth')
    color = stream.kind === 'undefined' || stream.kind === 'null' ? jsUndefined() : jsGet(stream, 'isTTY')
    if (jsTruthy(color)) {
      const depth = jsGet(stream, 'getColorDepth')
      color = jsIsCallable(depth) ? jsBoolean(jsToNumber(jsCall(depth, stream, [])) > 2) : jsBoolean(true)
    }
  }
  if (self.kind === 'object') {
    const entry = weakMapGetIntrinsic(optionsByInstance, self.value, noOptions)
    if (entry.value.kind === 'object' && (jsSameValue(stream, entry.out) || jsSameValue(stream, entry.err))) {
      if (jsGet(entry.value, 'colors').kind === 'undefined') jsSetMode(entry.value, 'colors', color, true)
      return entry.value
    }
  }
  return jsTruthy(color) ? colorInspectOptions : plainInspectOptions
}

function write(self: JsValue, stdout: boolean, value: JsValue): JsValue {
  const ignore = jsGet(self, '_ignoreErrors')
  const indent = jsGetProperty(self, groupIndent)
  const stream = jsGet(self, stdout ? '_stdout' : '_stderr')
  const handler = jsGet(self, stdout ? '_stdoutErrorHandler' : '_stderrErrorHandler')
  if (indent.kind !== 'string' || indent.value !== '') return jsFault('t2p: grouped Console writes need the indentation protocol')
  const text = jsString(jsToString(value) + '\n')
  if (ignore.kind === 'boolean' && !ignore.value) return jsCallMethod(stream, 'write', [text])
  try {
    const count = jsCallMethod(stream, 'listenerCount', [jsString('error')])
    if (count.kind === 'number' && count.value === 0) jsCallMethod(stream, 'once', [jsString('error'), noop])
    jsCallMethod(stream, 'write', [text, handler])
  } catch (error) {
    const e = error as JsValue
    if (jsTruthy(e) && jsSameValue(jsGet(e, 'name'), jsString('RangeError')) && jsSameValue(jsGet(e, 'message'), jsString('Maximum call stack size exceeded'))) jsThrow(e)
  } finally {
    jsCallMethod(stream, 'removeListener', [jsString('error'), noop])
  }
  return jsUndefined()
}

function initialize(callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue {
  if (newTarget.kind === 'undefined') return jsConstruct(callee, args)
  const options = jsArg(args, 0)
  let out = options, err = jsArg(args, 1), ignore = jsArg(args, 2)
  let mode = jsUndefined(), inspect = jsUndefined(), width = jsUndefined()
  if (jsTruthy(options) && !jsIsCallable(jsGet(options, 'write'))) {
    out = jsGet(options, 'stdout')
    err = jsGet(options, 'stderr')
    ignore = jsGet(options, 'ignoreErrors')
    mode = jsGet(options, 'colorMode')
    inspect = jsGet(options, 'inspectOptions')
    width = jsGet(options, 'groupIndentation')
  }
  if (err.kind === 'undefined') err = out
  requireWritable(out, 'stdout')
  requireWritable(err, 'stderr')
  if (mode.kind !== 'undefined' && mode.kind !== 'boolean' && !(mode.kind === 'string' && mode.value === 'auto')) {
    if (mode.kind === 'object') return jsFault('t2p: Console colorMode diagnostic needs object inspection')
    return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_VALUE', "The argument 'colorMode' must be one of: 'auto', true, false. Received " + inspectPrimitive(mode, 100, 0)))
  }
  if (width.kind !== 'undefined') {
    if (width.kind !== 'number') return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE', 'The "groupIndentation" argument must be of type number. Received ' + jsNodeReceived(width)))
    if (width.value % 1 !== 0 || width.value < 0 || width.value > 1000) {
      const expected = width.value % 1 !== 0 ? 'an integer' : '>= 0 && <= 1000'
      return jsThrow(jsNodeError(jsRangeErrorClass(), 'ERR_OUT_OF_RANGE', 'The value of "groupIndentation" is out of range. It must be ' + expected + '. Received ' + jsToString(width)))
    }
  }
  if (inspect.kind !== 'undefined') {
    if (inspect.kind !== 'object' || jsIsCallable(inspect) || jsIsArray(inspect))
      return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE', 'The "options.inspectOptions" property must be of type object. Received ' + jsNodeReceived(inspect)))
    if (inspect.value.internal.kind === 'map') return jsFault('t2p: Console inspect options Map needs its per-stream entries')
    const checks = jsSameValue(out, err) ? 1 : 2
    for (let i = 0; i < checks; i++)
      if (jsGet(inspect, 'colors').kind !== 'undefined' && jsGet(options, 'colorMode').kind !== 'undefined')
        return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INCOMPATIBLE_OPTION_PAIR', 'Option "options.inspectOptions.color" cannot be used in combination with option "colorMode"'))
    if (self.kind === 'object') weakMapSetIntrinsic(optionsByInstance, self.value, {out,err,value:inspect})
  }
  const keys = ownKeys(jsGet(callee, 'prototype'))
  for (let i = 0; i < keys.length; i++) {
    const key = keys[i]
    jsSetMode(self, key, functionBind(jsGet(self, key), [self]), true)
    const bound = jsGet(self, key)
    if (bound.kind !== 'object') return jsFault('t2p: Console bound method replacement needs a callable')
    defineData(bound.value, 'name', jsString(key), false, false, true)
  }
  hook(self, 'kBindStreamsEager', [out, err])
  hook(self, 'kBindProperties', [ignore.kind === 'undefined' ? jsBoolean(true) : ignore, mode.kind === 'undefined' ? jsString('auto') : mode, width])
  return jsUndefined()
}

export function jsElectronNodeConsole(): JsValue {
  if (moduleValue.kind !== 'undefined') return moduleValue
  const value = jsCreateNodeConsole(true)
  const ctor = jsSourceCallable('Console', 1, consoleConstructorText, true, true, initialize)
  const proto = jsGet(ctor, 'prototype')
  if (value.kind !== 'object' || ctor.kind !== 'object' || proto.kind !== 'object') return jsFault('t2p: invalid Console realm')
  const methods: JsValue[] = []
  for (let i = 0; i < consoleMethods.length; i++) {
    const row = consoleMethods[i]
    const key = row.symbol ? jsSymbolDescribed(row.key) : jsString(row.key)
    let fn = jsUndefined()
    if (row.alias < i) fn = methods[row.alias]
    else fn = jsSourceCallable(row.name, row.length, row.text, row.constructible, true,
      (callee:JsValue, newTarget:JsValue, self:JsValue, args:JsValue[]):JsValue =>
        methodCall(row.key, self, args))
    methods.push(fn)
    defineDataKey(proto.value, key, fn, row.enumerable, row.writable, row.configurable)
    if (row.symbol) {
      jsSetMode(hooks, row.key, key, true)
      jsAdmitSymbolKeys(value, [key])
      defineDataKey(value.value, key, fn, false, true, true)
    }
  }
  const hasInstance = jsSourceCallable('[Symbol.hasInstance]', 1, consoleHasInstanceText, true, true,
    (callee:JsValue, newTarget:JsValue, self:JsValue, args:JsValue[]):JsValue => jsGetProperty(jsArg(args, 0), isConsole))
  defineDataKey(ctor.value, jsWellKnownSymbol('hasInstance'), hasInstance, false, false, false)
  jsAdmitSymbolKeys(value, [isConsole])
  defineDataKey(value.value, isConsole, jsBoolean(true), false, true, true)
  const table = jsSourceCallable('table', 0, 'function () { [native code] }', false, true,
    (c:JsValue, t:JsValue, receiver:JsValue, args:JsValue[]):JsValue =>
      jsConsoleTable(value, jsArg(args, 0), jsArg(args, 1), jsDefaultConsoleInspectOptions))
  defineData(value.value, 'table', table, true, true, true)
  defineData(value.value, 'Console', ctor, true, true, true)
  moduleValue = value
  return value
}
