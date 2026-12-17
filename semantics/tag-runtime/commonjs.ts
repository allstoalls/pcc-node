'use t2 static'
import {nodeZlibCallables, nodeWorkerCallable} from './node_module_exports_metadata.ts'
import {jsNodePerformance} from './node_performance.ts'
import {jsNodeStreamEmitter} from './node_readable.ts'
import {jsNodeStream, jsNodeReadable} from './node_readable.ts'
import {jsNodeUtilIsPromise} from './node_util.ts'
import {jsNodeAsyncResourceClass, jsNodeCurrentResourceFunction} from './node_async_resource.ts'
import {jsNodeAsyncLocalStorageExport} from './node_async_local_storage.ts'
import {asyncHooksModuleKeys} from './node_async_resource_metadata.ts'
import {http2ModuleKeys, http2ConnectText, http2Constants} from './node_http2_metadata.ts'
import {nodeHttpStatuses, nodeHttpMethods, nodeHttpsModuleKeys, nodeFsModuleKeys, nodeTtyModuleKeys, nodeUtilModuleKeys, nodeZlibModuleKeys, nodeZlibConstants, nodeIsUint8ArrayCallable,
  nodeFsReadStreamCallable, nodeTtyIsattyCallable} from './node_http_metadata.ts'
import {jsElectronNodeFsSyncBinding} from './node_fs_sync.ts'
import {hostStdoutIsTerminal, hostStderrIsTerminal} from './host_process.ts'
import {jsHttpMessageClass} from './node_http_message.ts'
import {jsHttpServerClass, jsHttpCreateServer} from './node_http_server.ts'
import {jsNetServerClass, jsNetCreateServer} from './node_net_server.ts'
import {requireDefaultNodeHooks} from './node_module_hooks.ts'
import {nodeDeployedFile} from './node_module_location.ts'
import {posixDirname} from './posix_path.ts'
import { jsNodeIsByteView } from './node_web_crypto.ts'
import { jsAdmitSymbolKeys, jsDeferredProperty, jsWellKnownSymbol, jsSymbolText, jsSymbolDescribed, jsClassNew, jsErrorClass, jsErrorNew, jsDefineMethod, jsDefineAccessor, ordinaryInstanceOf } from './core.ts'
// CommonJS load/cache frames, independent of source-wrapper admission. TAG
// supplies original bodies and module-specific require functions. No source
// text is evaluated here; the callbacks compile through the shared frontend.
import {
  type JsValue, jsUndefined, objectPrototype, jsObjectValue, jsObjectNew,
  defineData, jsHostObject, jsNativeFunctionNew, jsSourceCallable, jsPartialHostObject, jsDefine, jsGet, jsSet, jsBoolean,
  jsTruthy, jsIsCallable, jsFault, jsThrow, jsThrowTypeError, jsFunctionWithArity, jsString, jsToString, jsNumber, jsNull,
  jsSourceHostFunction, jsFunctionPropertyBoundary, jsArg, jsTypeErrorClass, defineAccessor,
  jsCallMethod, jsArrayNew, jsArrayGlobal, jsReflectGlobal, jsGetIndex, jsSameValue, jsPrimordialGetPrototypeOf,
} from './core.ts'
import { jsNodeError, jsNodeNativeError, jsNodeReceived } from './node_errors.ts'
import {
  type JsAsyncCell, jsAsyncNewCell, jsAsyncInitializeCell,
  jsAsyncReadCell, jsAsyncWriteCell,
} from './async.ts'

export interface JsCommonJsFrame {
  object: JsValue
  exportsBinding: JsAsyncCell
  moduleBinding: JsAsyncCell
  requireBinding: JsAsyncCell
  thisValue: JsValue
  loadSnapshot: JsValue
}
export type JsCommonJsBody = (frame: JsCommonJsFrame) => void
export type JsCommonJsRequireFactory = (frame: JsCommonJsFrame) => JsValue
export interface JsCommonJsModule {
  body: JsCommonJsBody
  makeRequire: JsCommonJsRequireFactory
  cached: JsCommonJsFrame[]
  bundled: boolean
  initialUndefined: boolean
  relativeFilename: string
}

const modulePrototype = jsPartialHostObject(jsObjectValue(objectPrototype), 'Node Module.prototype',
  ['constructor', 'isPreloading', 'parent', 'load', 'require', '_compile'])
jsAdmitSymbolKeys(modulePrototype, [jsWellKnownSymbol('toPrimitive'), jsWellKnownSymbol('toStringTag')])

export function jsCommonJsModule(body: JsCommonJsBody, makeRequire: JsCommonJsRequireFactory): JsCommonJsModule {
  return jsLocatedCommonJsModule(body, makeRequire, '')
}

export function jsLocatedCommonJsModule(body: JsCommonJsBody, makeRequire: JsCommonJsRequireFactory, relativeFilename: string): JsCommonJsModule {
  return { body, makeRequire, cached: [], bundled: false, initialUndefined: false, relativeFilename }
}

/** Compiler-selected wrapped CommonJS has a hasRequired flag set before the
 * body, with no failed-load eviction. Its actual export slot may start undefined. */
export function jsBundlerCommonJsModule(body:JsCommonJsBody,makeRequire:JsCommonJsRequireFactory,initialUndefined:boolean):JsCommonJsModule{
  return {body,makeRequire,cached:[],bundled:true,initialUndefined,relativeFilename:''}
}

function initialized(name: string, value: JsValue): JsAsyncCell {
  const cell = jsAsyncNewCell(name, true)
  jsAsyncInitializeCell(cell, value)
  return cell
}

function freshFrame(bundled:boolean,initialUndefined:boolean,filename:string): JsCommonJsFrame {
  const exports:JsValue = initialUndefined ? {kind:'undefined'} : jsObjectNew()
  const blocked = ['id', 'parent', 'children', 'paths', 'isPreloading', 'require']
  if (filename === '') { blocked.push('filename'); blocked.push('path') }
  const object = bundled ? jsObjectNew() : jsPartialHostObject(modulePrototype, 'Node Module', blocked)
  if(!bundled)jsAdmitSymbolKeys(object, [jsWellKnownSymbol('toPrimitive'), jsWellKnownSymbol('toStringTag')])
  jsDefine(object, 'exports', exports)
  if (!bundled) {
    jsDefine(object, 'loaded', jsBoolean(false))
    if (filename !== '') {
      jsDefine(object, 'filename', jsString(filename))
      jsDefine(object, 'path', jsString(posixDirname(filename)))
    }
  }
  return { object, thisValue: exports, loadSnapshot: { kind: 'undefined' },
    exportsBinding: initialized('exports', exports),
    moduleBinding: initialized('module', object),
    requireBinding: jsAsyncNewCell('require', true) }
}

/** getExportsForCircularRequire: the exports of a module whose body still runs.
 * A replaced export value or a transpiled ES module is returned as it is now.
 * A plain object would take the prototype that warns about missing names. */
function circularExports(object: JsValue): JsValue {
  if (jsTruthy(jsGet(object, 'exports'))) {
    const inspected = jsGet(object, 'exports')
    if (!(inspected.kind === 'object' && inspected.value.internal.kind === 'proxy') &&
        jsSameValue(jsPrimordialGetPrototypeOf(jsGet(object, 'exports')), jsObjectValue(objectPrototype)) &&
        !jsTruthy(jsGet(jsGet(object, 'exports'), '__esModule'))) {
      return jsFault('t2p: CommonJS circular exports and warning/prototype behavior are not admitted')
    }
  }
  return jsGet(object, 'exports')
}

/** The loader owns the actual module object. Reassigning the wrapper's module
 * or exports parameter does not replace that cached object. */
export function jsCommonJsRequire(module: JsCommonJsModule): JsValue {
  if(module.bundled){
    if(module.cached.length!==0)return jsGet(module.cached[0].object,'exports')
    const frame=freshFrame(true,module.initialUndefined,'')
    module.cached.push(frame)
    const require=module.makeRequire(frame)
    if(!jsIsCallable(require))return jsFault('t2p: bundled require factory did not provide a callable')
    jsAsyncInitializeCell(frame.requireBinding,require)
    module.body(frame)
    return jsGet(frame.object,'exports')
  }
  if (module.cached.length !== 0) {
    const frame = module.cached[0]
    // Node observes the public loaded property on a cache hit, including a
    // user getter or an early truthy assignment during source execution.
    if (!jsTruthy(jsGet(frame.object, 'loaded'))) return circularExports(frame.object)
    return jsGet(frame.object, 'exports')
  }
  const filename = module.relativeFilename === '' ? '' : nodeDeployedFile(module.relativeFilename)
  const frame = freshFrame(false,false,filename)
  module.cached.push(frame)
  try {
    const require = module.makeRequire(frame)
    if (!jsIsCallable(require)) jsFault('t2p: CommonJS require factory did not provide a callable')
    jsAsyncInitializeCell(frame.requireBinding, require)
    module.body(frame)
    jsSet(frame.object, 'loaded', jsBoolean(true))
    // Node22 snapshots exports inside Module.prototype.load. A getter failure
    // here removes the cache, unlike failures in the later _load observations.
    frame.loadSnapshot = jsGet(frame.object, 'exports')
  } catch (error) {
    // Fresh cells/objects on the next attempt; escaped callbacks still own
    // their old frame and lexical captures through ordinary managed references.
    module.cached = []
    jsThrow(error as JsValue)
  }
  // Node22's post-load circular-prototype cleanup observes exports three
  // times when the first result is truthy. Proxy values/circular warning
  // prototypes are not in this profile; those checks cannot change a prototype,
  // but the getter observations and their failure/cache boundary still matter.
  const cleanupValue = jsGet(frame.object, 'exports')
  if (jsTruthy(cleanupValue)) {
    jsGet(frame.object, 'exports')
    const prototypeValue = jsGet(frame.object, 'exports')
    // A changing getter may return a nullish value on the prototype check,
    // even though the previous truthiness observation succeeded.
    if (prototypeValue.kind === 'undefined' || prototypeValue.kind === 'null') {
      jsThrowTypeError('Cannot convert undefined or null to object')
    }
  }
  // This getter is also outside module.load: failure retains the loaded cache.
  return jsGet(frame.object, 'exports')
}

/** Node22's default file-backed ESM translator shares the CJS loader/cache,
 * then consumes Module.prototype.load's independent exports snapshot. A prior
 * require may have returned a different value from a changing exports getter. */
export function jsCommonJsLoadForImport(module:JsCommonJsModule):JsValue{
  if(module.cached.length===0)jsCommonJsRequire(module)
  else if(!jsTruthy(jsGet(module.cached[0].object,'loaded')))jsCommonJsRequire(module)
  if(module.cached.length===0)return jsFault('t2p: imported CommonJS load lost its frame')
  const frame=module.cached[0]
  const snapshot=frame.loadSnapshot
  if(snapshot.kind!=='undefined'){
    frame.loadSnapshot={kind:'undefined'}
    return snapshot
  }
  return jsGet(frame.object,'exports')
}

export function jsCommonJsWrapperExports(frame: JsCommonJsFrame): JsValue {
  return jsAsyncReadCell(frame.exportsBinding)
}
export function jsCommonJsWrapperModule(frame: JsCommonJsFrame): JsValue {
  return jsAsyncReadCell(frame.moduleBinding)
}
export function jsCommonJsWrapperRequire(frame: JsCommonJsFrame): JsValue {
  return jsAsyncReadCell(frame.requireBinding)
}
export function jsCommonJsSetWrapperExports(frame: JsCommonJsFrame, value: JsValue): void {
  jsAsyncWriteCell(frame.exportsBinding, value)
}
export function jsCommonJsSetWrapperModule(frame: JsCommonJsFrame, value: JsValue): void {
  jsAsyncWriteCell(frame.moduleBinding, value)
}
export function jsCommonJsSetWrapperRequire(frame: JsCommonJsFrame, value: JsValue): void {
  jsAsyncWriteCell(frame.requireBinding, value)
}

/** The source wrapper passes these cells to ordinary captured functions. */
export function jsCommonJsParameter(frame: JsCommonJsFrame, name: string): JsAsyncCell {
  if (name === 'exports') return frame.exportsBinding
  if (name === 'module') return frame.moduleBinding
  if (name === 'require') return frame.requireBinding
  if (name === '__filename' || name === '__dirname') {
    const property = name === '__filename' ? 'filename' : 'path'
    return initialized(name, jsGet(frame.object, property))
  }
  jsFault('t2p: CommonJS source path parameters are not admitted')
  return frame.moduleBinding
}
export function jsCommonJsReceiver(frame: JsCommonJsFrame): JsValue { return frame.thisValue }

/** Compatibility factory for explicitly unlinked runtime frames. Source
 * project units now provide their own jsCommonJsMakeRequire factory. */
export function jsCommonJsUnlinkedRequire(frame: JsCommonJsFrame): JsValue {
  return jsFunctionWithArity('require', 1, (self: JsValue, args: JsValue[]): JsValue =>
    jsFault('t2p: CommonJS source require is not linked'))
}

export type JsCommonJsResolver = (specifier: string) => JsValue

/** A real source require value per activation. The generated resolver only
 * selects captured modules; invocation, argument validation and aliasing stay
 * ordinary source-runtime function behavior. */
export function jsCommonJsMakeRequire(resolve: JsCommonJsResolver, sourceText: string): JsValue {
  const value = jsSourceHostFunction('require', 1, (self: JsValue, args: JsValue[]): JsValue => {
    const id = jsArg(args, 0)
    if (id.kind !== 'string') return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE',
      `The "id" argument must be of type string. Received ${jsNodeReceived(id)}`))
    if (id.value === '') return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_VALUE',
      "The argument 'id' must be a non-empty string. Received ''"))
    requireDefaultNodeHooks()
    return resolve(id.value)
  }, (self: JsValue, args: JsValue[]): JsValue => jsFault('t2p: constructing CommonJS require is not admitted'), sourceText)
  jsFunctionPropertyBoundary(value, 'Node require', ['resolve', 'main', 'extensions', 'cache', 'prototype', 'caller', 'arguments'])
  return jsAdmitSymbolKeys(value, [jsWellKnownSymbol('toPrimitive'), jsWellKnownSymbol('toStringTag'), jsWellKnownSymbol('hasInstance')])
}

export function jsCommonJsUnresolved(specifier: string): JsValue {
  return jsFault(`t2p: CommonJS require target is outside the captured request graph: ${specifier}`)
}

/** An optional package the locked installation does not contain. The require stack
 * in message, stack and requireStack names deployed files, so each stops by name. */
export function jsCommonJsNotFound(specifier: string): JsValue {
  const error = jsErrorNew(jsErrorClass(), `Cannot find module '${specifier}'`)
  if (error.kind !== 'object') return error
  const label = 'the require stack of missing CommonJS module ' + specifier
  for (let i = 0; i < error.value.props.length; i++) {
    const p = error.value.props[i]
    if (p.key.kind === 'string' && (p.key.value === 'stack' || p.key.value === 'message')) p.unimplemented = label
  }
  defineData(error.value, 'code', jsString('MODULE_NOT_FOUND'), true, true, true)
  jsDeferredProperty(error, 'requireStack', label, false, true)
  return jsThrow(error)
}

let assertModuleValue: JsValue = jsUndefined()
function assertFailure(args: JsValue[], prototype: JsValue): JsValue {
  const actual = jsArg(args, 0)
  if (jsTruthy(actual)) return jsUndefined()
  const supplied = jsArg(args, 1)
  // internal/util.isError uses the native brand or the intrinsic instanceof.
  if (supplied.kind === 'object' && (supplied.value.internal.kind === 'error' ||
      supplied.value.builtinTag === 'Error' || ordinaryInstanceOf(supplied, jsErrorClass()))) return jsThrow(supplied)

  const generated = supplied.kind === 'undefined' || supplied.kind === 'null'
  let message = ''
  if (args.length === 0) message = 'No value argument passed to `assert.ok()`'
  else if (!generated) message = supplied.kind === 'symbol' ? jsSymbolText(supplied.value) : jsToString(supplied)
  const error = jsErrorNew(jsErrorClass(), message)
  if (error.kind !== 'object') return jsFault('t2p: missing assertion error storage')
  error.value.proto = prototype
  for (let i = 0; i < error.value.props.length; i++) {
    const property = error.value.props[i], key = property.key
    if (key.kind === 'string') {
      if (key.value === 'message' && generated && args.length !== 0)
        property.unimplemented = 'node:assert generated diagnostic needs the original call-site expression'
      if (key.value === 'stack') property.unimplemented = 'node:assert stack needs the original source call stack'
    }
  }
  jsDefine(error, 'generatedMessage', jsBoolean(generated))
  jsDefineMethod(error, 'name', jsString('AssertionError'))
  jsDefine(error, 'code', jsString('ERR_ASSERTION'))
  jsDefine(error, 'actual', actual)
  jsDefine(error, 'expected', jsBoolean(true))
  jsDefine(error, 'operator', jsString('=='))
  jsDefine(error, 'diff', jsString('simple'))
  return jsThrow(error)
}

export function jsElectronNodeAssertModule(): JsValue {
  if (assertModuleValue.kind === 'undefined') {
    const assertion = jsClassNew('AssertionError', (self: JsValue, args: JsValue[]): JsValue =>
      jsFault('t2p: explicit node:assert.AssertionError construction needs its options protocol'), jsErrorClass())
    const prototype = jsGet(assertion, 'prototype')
    jsDefineMethod(prototype, 'toString', jsFunctionWithArity('toString', 0, (self: JsValue, args: JsValue[]): JsValue =>
      jsString(jsToString(jsGet(self, 'name')) + ' [' + jsToString(jsGet(self, 'code')) + ']: ' + jsToString(jsGet(self, 'message')))))
    const value = jsFunctionWithArity('ok', 0, (self: JsValue, args: JsValue[]): JsValue => assertFailure(args, prototype))
    jsDefine(value, 'AssertionError', assertion)
    jsDeferredProperty(value, 'CallTracker', 'node:assert.CallTracker', false, true)
    jsDefine(value, 'ok', value)
    const others = ['fail', 'equal', 'notEqual', 'deepEqual', 'notDeepEqual', 'deepStrictEqual',
      'notDeepStrictEqual', 'strictEqual', 'notStrictEqual', 'partialDeepStrictEqual', 'match',
      'doesNotMatch', 'throws', 'rejects', 'doesNotThrow', 'doesNotReject', 'ifError', 'strict', 'Assert']
    for (let i = 0; i < others.length; i++) jsDeferredProperty(value, others[i], 'node:assert.' + others[i], false, true)
    assertModuleValue = value
  }
  return assertModuleValue
}

declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string
function netUnits(text:string):number[]{return utf16UnitsIntrinsic(text)}
function netText(units:number[],low:number,high:number):string{return utf16StringIntrinsic(units,low,high)}
function netSplit(text:string,separator:number):string[]{
  const units=netUnits(text)
  const out:string[]=[]
  let start=0
  for(let i=0;i<=units.length;i++)if(i===units.length||units[i]===separator){out.push(netText(units,start,i));start=i+1}
  return out
}
function netDouble(text:string,from:number):number{
  const units=netUnits(text)
  for(let i=from;i+1<units.length;i++)if(units[i]===58&&units[i+1]===58)return i
  return -1
}
function netHex(code:number):boolean{return (code>=48&&code<=57)||(code>=65&&code<=70)||(code>=97&&code<=102)}
function netGroup(text:string):boolean{
  const units=netUnits(text)
  if(units.length===0||units.length>4)return false
  for(let i=0;i<units.length;i++)if(!netHex(units[i]))return false
  return true
}
function netIPv4(text:string):boolean{
  const parts=netSplit(text,46)
  if(parts.length!==4)return false
  for(let i=0;i<4;i++){
    const units=netUnits(parts[i])
    if(units.length===0||units.length>3)return false
    if(units.length>1&&units[0]===48)return false
    let value=0
    for(let j=0;j<units.length;j++){const code=units[j];if(code<48||code>57)return false;value=value*10+(code-48)}
    if(value>255)return false
  }
  return true
}
function netZoneChar(code: number): boolean {
  return (code >= 48 && code <= 57) || (code >= 65 && code <= 90) || (code >= 97 && code <= 122)
    || code === 45 || code === 46 || code === 58
}

// A trailing dotted quad consumes two of the eight 16-bit groups.
function netGroupCount(parts: string[], allowIPv4Tail: boolean): number {
  let count = 0
  for (let i = 0; i < parts.length; i++) {
    if (netGroup(parts[i])) count++
    else if (allowIPv4Tail && i + 1 === parts.length && netIPv4(parts[i])) count += 2
    else return -1
  }
  return count
}

function netIPv6(text: string): boolean {
  const units = netUnits(text)
  let end = units.length
  for (let i = 0; i < units.length; i++) {
    if (units[i] === 37) {
      if (i + 1 === units.length) return false
      for (let j = i + 1; j < units.length; j++) if (!netZoneChar(units[j])) return false
      end = i
      break
    }
  }
  const address = netText(units, 0, end)
  const split = netDouble(address, 0)
  if (split < 0) return netGroupCount(netSplit(address, 58), true) === 8
  const head = split === 0 ? 0 : netGroupCount(netSplit(netText(units, 0, split), 58), false)
  const tail = split + 2 === end ? 0 : netGroupCount(netSplit(netText(units, split + 2, end), 58), true)
  return head >= 0 && tail >= 0 && head + tail < 8
}

let nodeNetValue: JsValue = jsUndefined()
export function jsElectronNodeNetModule(): JsValue {
  if (nodeNetValue.kind === 'undefined') {
    const value = jsObjectNew()
    const keys = ['_createServerHandle', '_normalizeArgs', 'BlockList', 'SocketAddress', 'BoundSocket',
      'connect', 'createConnection', 'createServer', 'isIP', 'isIPv4', 'isIPv6', 'Server', 'Socket', 'Stream',
      'getDefaultAutoSelectFamily', 'setDefaultAutoSelectFamily', 'getDefaultAutoSelectFamilyAttemptTimeout', 'setDefaultAutoSelectFamilyAttemptTimeout']
    for (let i = 0; i < keys.length; i++) {
      const key = keys[i]
      if (key === 'isIP' || key === 'isIPv4' || key === 'isIPv6') {
        jsDefine(value, key, jsFunctionWithArity(key, 1, (self: JsValue, args: JsValue[]): JsValue => {
          const input = jsArg(args, 0)
          if (key === 'isIPv4') return jsBoolean(netIPv4(jsToString(input)))
          if (key === 'isIPv6') return jsBoolean(netIPv6(jsToString(input)))
          // Node tests two regular expressions. Each performs its own ToString.
          if (netIPv4(jsToString(input))) return jsNumber(4)
          return jsNumber(netIPv6(jsToString(input)) ? 6 : 0)
        }))
      } else if (key === 'createServer') jsDefine(value, key, jsNetCreateServer())
      else if (key === 'Server') jsDefine(value, key, jsNetServerClass())
      else jsDeferredProperty(value, key, 'node:net.' + key, key === 'BlockList' || key === 'SocketAddress', true)
    }
    nodeNetValue = value
  }
  return nodeNetValue
}

let nodeHttpValue: JsValue = jsUndefined()
export function jsElectronNodeHttpModule(): JsValue {
  if (nodeHttpValue.kind === 'undefined') {
    const value = jsObjectNew()
    const keys = ['_connectionListener', 'METHODS', 'STATUS_CODES', 'Agent', 'ClientRequest', 'IncomingMessage',
      'OutgoingMessage', 'Server', 'ServerResponse', 'createServer', 'validateHeaderName', 'validateHeaderValue',
      'get', 'request', 'setMaxIdleHTTPParsers', 'setGlobalProxyFromEnv', 'maxHeaderSize', 'globalAgent',
      'WebSocket', 'CloseEvent', 'MessageEvent']
    for (let i = 0; i < keys.length; i++) {
      const key = keys[i]
      if (key === 'maxHeaderSize') {
        const get = jsFunctionWithArity('get', 0, (self: JsValue, args: JsValue[]): JsValue => jsNumber(16384))
        jsDefineAccessor(value, key, get, jsUndefined(), true)
      } else if (key === 'createServer') jsDefine(value, key, jsHttpCreateServer())
      else if (key === 'Server') jsDefine(value, key, jsHttpServerClass())
      else if (key === 'IncomingMessage' || key === 'OutgoingMessage' || key === 'ServerResponse') jsDefine(value, key, jsHttpMessageClass(key))
      else if (key === 'STATUS_CODES') {
        const codes = jsObjectNew(), rows = nodeHttpStatuses()
        for (let k = 0; k < rows.length; k++) jsDefine(codes, jsToString(jsNumber(rows[k].code)), jsString(rows[k].text))
        jsDefine(value, key, codes)
      } else if (key === 'METHODS') {
        const methods: JsValue[] = []
        for (let k = 0; k < nodeHttpMethods.length; k++) methods.push(jsString(nodeHttpMethods[k]))
        jsDefine(value, key, jsArrayNew(methods))
      } else jsDeferredProperty(value, key, 'node:http.' + key,
        key === 'globalAgent' || key === 'WebSocket' || key === 'CloseEvent' || key === 'MessageEvent', true)
    }
    nodeHttpValue = value
  }
  return nodeHttpValue
}

let nodeHttpsValue: JsValue = jsUndefined()
/** node:https: every member needs the native TLS server or the client Agent. */
export function jsElectronNodeHttpsModule(): JsValue {
  if (nodeHttpsValue.kind === 'undefined') {
    const value = jsObjectNew()
    for (let i = 0; i < nodeHttpsModuleKeys.length; i++) {
      const key = nodeHttpsModuleKeys[i]
      jsDeferredProperty(value, key, 'node:https.' + key, key === 'globalAgent', true)
    }
    nodeHttpsValue = value
  }
  return nodeHttpsValue
}

let nodeWorkerValue: JsValue = jsUndefined()
/** worker_threads.Worker. Constructing one needs a second translated program. */
function workerClass(): JsValue {
  if (nodeWorkerValue.kind === 'undefined') {
    const m = nodeWorkerCallable, emitter = jsNodeStreamEmitter()
    const value = jsSourceCallable(m.name, m.length, m.text, true, true,
      (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue =>
        newTarget.kind === 'undefined' ? jsThrowTypeError("Class constructor Worker cannot be invoked without 'new'")
          : jsFault('t2p: node:worker_threads Worker construction is not translated yet'))
    const prototype = jsGet(value, 'prototype')
    if (value.kind !== 'object' || prototype.kind !== 'object') return jsFault('t2p: missing node:worker_threads Worker storage')
    value.value.proto = emitter.value
    prototype.value.proto = emitter.prototype
    prototype.value.propertyBoundary = 'node:worker_threads Worker.prototype'
    nodeWorkerValue = value
  }
  return nodeWorkerValue
}

/** A named ES import of one of these builtins reads the builtin's own export. */
export function jsElectronNodeNetworkBinding(module: string, name: string): JsValue {
  if (module === 'http') return jsGet(jsElectronNodeHttpModule(), name)
  if (module === 'https') return jsGet(jsElectronNodeHttpsModule(), name)
  if (module === 'net') return jsGet(jsElectronNodeNetModule(), name)
  if (module === 'zlib') return jsGet(jsElectronNodeZlibModule(), name)
  // perf_hooks.performance is the global Performance object itself.
  if (module === 'perf_hooks' && name === 'performance') return jsNodePerformance()
  if (module === 'worker_threads' && name === 'Worker') return workerClass()
  return jsFault('t2p: node:' + module + ' is not translated yet')
}

let nodeFsValue: JsValue = jsUndefined(), fsReadStream: JsValue = jsUndefined()
/** fs.ReadStream, a Readable subclass other streams are tested against. */
function readStreamClass(): JsValue {
  if (fsReadStream.kind === 'undefined') {
    const m = nodeFsReadStreamCallable
    const value = jsSourceCallable(m.name, m.length, m.text, true, true,
      (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => jsFault('t2p: node:fs ReadStream construction is not translated yet'))
    const prototype = jsGet(value, 'prototype'), readable = jsNodeReadable()
    if (value.kind !== 'object' || prototype.kind !== 'object') return jsFault('t2p: missing node:fs ReadStream storage')
    value.value.proto = readable
    prototype.value.proto = jsGet(readable, 'prototype')
    prototype.value.propertyBoundary = 'node:fs ReadStream.prototype'
    fsReadStream = value
  }
  return fsReadStream
}
/** node:fs as a CommonJS value. Members without their own runtime are named boundaries. */
export function jsElectronNodeFsModule(): JsValue {
  if (nodeFsValue.kind === 'undefined') {
    const value = jsObjectNew()
    const ready = ['existsSync', 'mkdirSync', 'readFileSync', 'readdirSync', 'statSync', 'writeFileSync']
    for (let i = 0; i < nodeFsModuleKeys.length; i++) {
      const key = nodeFsModuleKeys[i]
      let bound = false
      for (let k = 0; k < ready.length; k++) if (ready[k] === key) bound = true
      if (bound) jsDefine(value, key, jsElectronNodeFsSyncBinding(key))
      else if (key === 'ReadStream') {
        const get = jsFunctionWithArity('get ReadStream', 0, (self: JsValue, args: JsValue[]): JsValue => readStreamClass())
        const set = jsFunctionWithArity('set ReadStream', 1, (self: JsValue, args: JsValue[]): JsValue => { fsReadStream = jsArg(args, 0); return jsUndefined() })
        jsDefineAccessor(value, key, get, set, true)
      } else jsDeferredProperty(value, key, 'node:fs.' + key, key === 'WriteStream' || key === 'FileReadStream' ||
        key === 'FileWriteStream' || key === 'Utf8Stream' || key === 'promises', true)
    }
    nodeFsValue = value
  }
  return nodeFsValue
}

let nodeTtyValue: JsValue = jsUndefined()
/** node:tty: isatty for the standard output descriptors; the streams are boundaries. */
export function jsElectronNodeTtyModule(): JsValue {
  if (nodeTtyValue.kind === 'undefined') {
    const value = jsObjectNew()
    for (let i = 0; i < nodeTtyModuleKeys.length; i++) {
      const key = nodeTtyModuleKeys[i]
      if (key === 'isatty') {
        const m = nodeTtyIsattyCallable
        jsDefine(value, key, jsSourceCallable(m.name, m.length, m.text, true, true, (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => {
          const fd = jsArg(args, 0)
          // Number.isInteger and uv_guess_handle's int range.
          if (fd.kind !== 'number' || fd.value % 1 !== 0 || fd.value < 0 || fd.value > 2147483647) return jsBoolean(false)
          if (fd.value === 1) return jsBoolean(hostStdoutIsTerminal())
          if (fd.value === 2) return jsBoolean(hostStderrIsTerminal())
          return jsFault('t2p: tty.isatty for a descriptor other than 1 and 2 is not translated yet')
        }))
      } else jsDeferredProperty(value, key, 'node:tty.' + key, false, true)
    }
    nodeTtyValue = value
  }
  return nodeTtyValue
}

let nodeUtilValue:JsValue=jsUndefined()
/** Electron Node node:util surface used by undici: debuglog. With NODE_DEBUG
 * unset the returned logger is a no-op, which is the Host's configuration.
 * Members without their own runtime are named boundaries. */
export function jsElectronNodeUtilModule():JsValue{
  if(nodeUtilValue.kind==='undefined'){
    const value=jsObjectNew()
    if(value.kind!=='object')return value
    const debuglog=jsFunctionWithArity('debuglog',1,(self:JsValue,args:JsValue[]):JsValue=>{
      const section=args.length>0&&args[0].kind==='string'?args[0].value:''
      return jsFunctionWithArity('logger',0,(inner:JsValue,innerArgs:JsValue[]):JsValue=>jsUndefined())
    })
    for(let i=0;i<nodeUtilModuleKeys.length;i++){
      const key=nodeUtilModuleKeys[i]
      if(key==='debuglog')jsDefine(value,key,debuglog)
      else if(key==='types')jsDefine(value,key,jsElectronNodeUtilTypesModule())
      else jsDeferredProperty(value,key,'node:util.'+key,key==='aborted'||key==='transferableAbortSignal'||key==='transferableAbortController',true)
    }
    nodeUtilValue=value
  }
  return nodeUtilValue
}

let nodeTlsValue:JsValue=jsUndefined()
/** Electron Node node:tls surface required by undici: connect is an explicit
 * native TLS provider boundary; the default Host path does not call it. */
export function jsElectronNodeTlsModule():JsValue{
  if(nodeTlsValue.kind==='undefined'){
    const value=jsObjectNew()
    if(value.kind!=='object')return value
    const connect=jsFunctionWithArity('connect',0,(self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: tls.connect needs the native TLS provider'))
    jsSet(value,'connect',connect)
    nodeTlsValue=value
  }
  return nodeTlsValue
}

/** The CommonJS export is the Stream constructor itself. */
export function jsElectronNodeStreamModule():JsValue { return jsNodeStream() }

let nodeQuerystringValue:JsValue=jsUndefined()
declare function utf8BytesIntrinsic(value:string):number[]
declare function utf16StringIntrinsic(value:number[],low:number,high:number):string
function querystringUnreserved(byte:number):boolean{
  if(byte>=65&&byte<=90)return true
  if(byte>=97&&byte<=122)return true
  if(byte>=48&&byte<=57)return true
  return byte===45||byte===95||byte===46||byte===33||byte===126||byte===42||byte===40||byte===41||byte===39
}
function querystringEscape(text:string):string{
  const bytes=utf8BytesIntrinsic(text),out:number[]=[]
  for(let i=0;i<bytes.length;i++){
    const byte=bytes[i]
    if(querystringUnreserved(byte))out.push(byte)
    else{
      out.push(37)
      const high=(byte-(byte%16))/16,low=byte%16
      out.push(high<10?48+high:65+high-10)
      out.push(low<10?48+low:65+low-10)
    }
  }
  return utf16StringIntrinsic(out,0,out.length)
}
/** Electron Node node:querystring surface used by undici: stringify. */
export function jsElectronNodeQuerystringModule():JsValue{
  if(nodeQuerystringValue.kind==='undefined'){
    const value=jsObjectNew()
    if(value.kind!=='object')return value
    const stringify=jsFunctionWithArity('stringify',4,(self:JsValue,args:JsValue[]):JsValue=>{
      const source=jsArg(args,0)
      if(source.kind!=='object')jsThrowTypeError('querystring.stringify expects an object')
      const separate=args.length>1&&args[1].kind==='string'?args[1].value:'&'
      const equals=args.length>2&&args[2].kind==='string'?args[2].value:'='
      const keys=jsCallMethod(jsReflectGlobal(),'ownKeys',[source])
      let out=''
      let first=true
      const keyCount=jsGet(keys,'length')
      const count=keyCount.kind==='number'?keyCount.value:0
      for(let k=0;k<count;k++){
        const key=jsGetIndex(keys,k)
        if(key.kind!=='string')continue
        const name=querystringEscape(key.value)
        const raw=jsGet(source,key.value)
        if(raw.kind==='object'&&jsTruthy(jsCallMethod(jsArrayGlobal(),'isArray',[raw]))){
          const length=jsGet(raw,'length')
          const n=length.kind==='number'?length.value:0
          for(let i=0;i<n;i++){
            const item=jsGetIndex(raw,i)
            const text=item.kind==='null'||item.kind==='undefined'?'':jsToString(item)
            if(!first)out+=separate
            first=false
            out+=name+equals+querystringEscape(text)
          }
        }else{
          const text=raw.kind==='null'||raw.kind==='undefined'?'':jsToString(raw)
          if(!first)out+=separate
          first=false
          out+=name+equals+querystringEscape(text)
        }
      }
      return jsString(out)
    })
    jsSet(value,'stringify',stringify)
    nodeQuerystringValue=value
  }
  return nodeQuerystringValue
}

let nodeDnsValue:JsValue=jsUndefined()
/** Electron Node node:dns surface used by undici: lookup is an explicit
 * native DNS provider boundary; the default Host path does not call it. */
export function jsElectronNodeDnsModule():JsValue{
  if(nodeDnsValue.kind==='undefined'){
    const value=jsObjectNew()
    if(value.kind!=='object')return value
    const lookup=jsFunctionWithArity('lookup',3,(self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: dns.lookup needs the native DNS provider'))
    jsSet(value,'lookup',lookup)
    nodeDnsValue=value
  }
  return nodeDnsValue
}

let nodeZlibValue: JsValue = jsUndefined()

/** node:zlib. Packages test for factories, read constants and store factories at
 * load; invoking one needs its native codec and Transform stream. */
export function jsElectronNodeZlibModule(): JsValue {
  if (nodeZlibValue.kind === 'undefined') {
    const value = jsObjectNew(), constants = jsObjectNew()
    if (value.kind !== 'object' || constants.kind !== 'object') return jsFault('t2p: missing node:zlib storage')
    constants.value.proto = jsNull()
    const source = 'function(options) {\n      return new ctor(options);\n    }'
    const rows = nodeZlibConstants()
    for (let i = 0; i < rows.length; i++) {
      defineData(constants.value, rows[i].key, jsNumber(rows[i].value), true, false, false)
      if (rows[i].own) defineData(value.value, rows[i].key, jsNumber(rows[i].value), false, false, false)
    }
    for (let i = 0; i < nodeZlibModuleKeys.length; i++) {
      const key = nodeZlibModuleKeys[i]
      const units = utf16UnitsIntrinsic(key)
      // create<Codec>: the only keys that start with "create".
      const factory = units.length > 6 && units[0] === 99 && units[1] === 114 && units[2] === 101 && units[3] === 97 && units[4] === 116 && units[5] === 101
      if (factory) defineData(value.value, key, jsSourceCallable(key, 1, source, true, true,
        (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue =>
          jsFault('t2p: node:zlib.' + key + ' needs the native compression stream provider')), true, false, true)
      else if (key === 'constants') defineData(value.value, key, constants, true, false, false)
      else {
        let bound = false
        for (let k = 0; k < nodeZlibCallables.length; k++) if (nodeZlibCallables[k].key === key) {
          const m = nodeZlibCallables[k]
          defineData(value.value, key, jsSourceCallable(m.name, m.length, m.text, m.constructible, true,
            (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue =>
              jsFault('t2p: node:zlib.' + key + ' needs the native compression stream provider')), true, true, true)
          bound = true
        }
        if (!bound) jsDeferredProperty(value, key, 'node:zlib.' + key, false, true)
      }
    }
    nodeZlibValue = value
  }
  return nodeZlibValue
}

let nodeAsyncHooksValue: JsValue = jsUndefined()

export function jsElectronNodeAsyncHooksModule(): JsValue {
  if (nodeAsyncHooksValue.kind !== 'undefined') return nodeAsyncHooksValue
  const value = jsObjectNew()
  for (let i = 0; i < asyncHooksModuleKeys.length; i++) {
    const name = asyncHooksModuleKeys[i]
    if (name === 'AsyncResource') jsDefine(value, name, jsNodeAsyncResourceClass())
    else if (name === 'executionAsyncResource') jsDefine(value, name, jsNodeCurrentResourceFunction())
    else if (name === 'AsyncLocalStorage' && value.kind === 'object') defineAccessor(value.value, name, jsNodeAsyncLocalStorageExport(), jsUndefined(), true)
    else jsDeferredProperty(value, name, 'node:async_hooks.' + name, false, true)
  }
  nodeAsyncHooksValue = value
  return value
}

/** A named ES import of node:async_hooks reads the builtin's own export. */
export function jsElectronNodeAsyncHooksBinding(name: string): JsValue {
  if (name !== 'AsyncLocalStorage') return jsFault('t2p: node:async_hooks import needs its admitted export: ' + name)
  return jsGet(jsElectronNodeAsyncHooksModule(), name)
}

let nodeHttp2Value: JsValue = jsUndefined()

export function jsElectronNodeHttp2Module(): JsValue {
  if (nodeHttp2Value.kind !== 'undefined') return nodeHttp2Value
  const moduleValue = jsObjectNew()
  const constants = jsObjectNew()
  if (constants.kind !== 'object') return jsFault('t2p: missing HTTP/2 constants object')
  for (let i = 0; i < http2Constants.length; i++) {
    const row = http2Constants[i]
    defineData(constants.value, row.name, row.value, row.enumerable, false, false)
  }
  for (let i = 0; i < http2ModuleKeys.length; i++) {
    const name = http2ModuleKeys[i]
    if (name === 'constants') jsDefine(moduleValue, name, constants)
    else if (name === 'connect') {
      const connect = jsSourceCallable('connect', 3, http2ConnectText, true, true,
        (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue =>
          jsFault('t2p: node:http2.connect needs the native HTTP/2 session provider'))
      jsDefine(moduleValue, name, connect)
    } else if (name === 'sensitiveHeaders') jsDefine(moduleValue, name, jsSymbolDescribed('sensitiveHeaders'))
    else jsDeferredProperty(moduleValue, name, 'node:http2.' + name, false, true)
  }
  nodeHttp2Value = moduleValue
  return moduleValue
}

let nodeUtilTypesValue: JsValue = jsUndefined()

/** undici asks node:util/types whether a value is an ArrayBuffer. The value
 * model has no ArrayBuffer construction of its own, so this finite surface
 * classifies every representable value and admits only a host object that
 * names itself an ArrayBuffer. */
export function jsElectronNodeUtilTypesModule(): JsValue {
  if (nodeUtilTypesValue.kind === 'undefined') {
    const value = jsHostObject(jsObjectValue(objectPrototype), 'node:util/types', ['isArrayBuffer', 'isPromise', 'isUint8Array'], false)
    if (value.kind !== 'object') return value
    const classify = (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => {
      const input = jsArg(args, 0)
      if (input.kind !== 'object') return jsBoolean(false)
      const internal = input.value.internal
      if (internal.kind === 'byte_buffer') return jsBoolean(true)
      return jsBoolean(false)
    }
    const isArrayBuffer = jsSourceCallable('', 0, 'function () { [native code] }', false, true, classify)
    defineData(value.value, 'isArrayBuffer', isArrayBuffer, true, true, true)
    defineData(value.value, 'isPromise', jsNodeUtilIsPromise(), true, true, true)
    const typed = nodeIsUint8ArrayCallable
    defineData(value.value, 'isUint8Array', jsSourceCallable(typed.name, typed.length, typed.text, true, true,
      (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => jsBoolean(jsNodeIsByteView(jsArg(args, 0)))), true, true, true)
    nodeUtilTypesValue = value
  }
  return nodeUtilTypesValue
}

let nodeSqliteValue: JsValue = jsUndefined()

function sqliteConstruct(self: JsValue, args: JsValue[]): JsValue {
  const path = jsArg(args, 0)
  // Objects need the native URL / Uint8Array brand checks.
  if (path.kind !== 'object' && path.kind !== 'string')
    return jsThrow(jsNodeNativeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE',
      'The "path" argument must be a string, Uint8Array, or URL without null bytes.'))
  return jsFault('t2p: constructing node:sqlite.DatabaseSync needs the native SQLite provider')
}

/** The optional undici SQLite cache loads DatabaseSync inside its constructor. */
export function jsElectronNodeSqliteModule(): JsValue {
  if (nodeSqliteValue.kind === 'undefined') {
    const value = jsPartialHostObject(jsObjectValue(objectPrototype), 'node:sqlite',
      ['StatementSync', 'Session', 'constants', 'backup'])
    const constructor = jsNativeFunctionNew('DatabaseSync', 0, (self: JsValue, args: JsValue[]): JsValue =>
      jsThrow(jsNodeNativeError(jsTypeErrorClass(), 'ERR_CONSTRUCT_CALL_REQUIRED', 'Cannot call constructor without `new`')), sqliteConstruct)
    const prototype = jsHostObject(jsObjectValue(objectPrototype), 'DatabaseSync.prototype', ['constructor'], false)
    if (constructor.kind !== 'object' || prototype.kind !== 'object') return jsFault('t2p: missing SQLite constructor')
    defineData(constructor.value, 'prototype', prototype, false, true, false)
    defineData(prototype.value, 'constructor', constructor, false, true, true)
    jsDefine(value, 'DatabaseSync', constructor)
    nodeSqliteValue = value
  }
  return nodeSqliteValue
}
