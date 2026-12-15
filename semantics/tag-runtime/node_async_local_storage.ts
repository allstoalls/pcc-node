'use t2 static'
// AsyncLocalStorage of Electron 44.7.0 run as Node 24.21.0. With
// --async-context-frame (the Node 24 default) Node selects
// lib/internal/async_local_storage/async_context_frame.js: a store's value
// lives in the AsyncContextFrame Map held by V8's continuation-preserved
// embedder data, which the runtime keeps as its continuation slot and carries
// through promise reactions, nextTick, timers, AsyncResource and handle
// callbacks. AsyncResource.bind (behind bind and snapshot) and RunScope
// (withScope) keep named boundaries.
import {type JsValue, type JsObject, jsUndefined, jsNull, jsString, jsArg, jsGet, jsCall, jsObjectNew,
  jsIsArray, jsIsCallable, jsSameValue, jsSourceCallable, jsSourceHostFunction, jsThrow, jsThrowTypeError,
  jsTypeErrorClass, jsFault, jsToString, defineData, defineAccessor, jsArrayNew, reflectApply,
  jsContinuationData, jsSetContinuationData, jsContinuationFrameNew, jsContinuationFrameHas,
  jsContinuationFrameGet, jsContinuationFrameDelete} from './core.ts'
import {jsNodeError, jsNodeReceived} from './node_errors.ts'
import {type AsyncLocalStorageMember, asyncLocalStorageClassText, asyncLocalStorageLength, asyncLocalStorageExport,
  asyncLocalStorageMembers, asyncLocalStorageStatics} from './node_async_local_storage_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V

// The private fields #defaultValue and #name.
interface StorageFields { defaultValue: JsValue; name: JsValue }
const storages = weakMapNewIntrinsic<JsObject,StorageFields>()
let storageClass: JsValue = jsUndefined()

function noFields(): StorageFields { return {defaultValue: jsUndefined(), name: jsUndefined()} }

/** this.#field: the brand check of a private member read. */
function fieldsOf(self: JsValue, field: string): StorageFields {
  if (self.kind === 'object' && weakMapHasIntrinsic(storages, self.value)) return weakMapGetIntrinsic(storages, self.value, noFields())
  jsThrowTypeError('Cannot read private member ' + field + ' from an object whose class did not declare it')
  return noFields()
}

/** this.key(...args), with V8's message for a member that is not callable. */
function callThis(self: JsValue, key: string, args: JsValue[]): JsValue {
  const method = jsGet(self, key)
  if (!jsIsCallable(method)) return jsThrowTypeError('this.' + key + ' is not a function')
  return jsCall(method, self, args)
}

/** The field initializers, then the constructor body. */
function construct(self: JsValue, args: JsValue[]): JsValue {
  if (self.kind !== 'object') return jsFault('t2p: AsyncLocalStorage needs its original receiver')
  if (weakMapHasIntrinsic(storages, self.value)) return jsThrowTypeError('Cannot initialize #defaultValue twice on the same object')
  const fields = noFields()
  weakMapSetIntrinsic(storages, self.value, fields)
  let options = jsArg(args, 0)
  if (options.kind === 'undefined') options = jsObjectNew()
  // validateObject(options, 'options') with its default flags.
  if (options.kind !== 'object' || jsIsArray(options) || jsIsCallable(options))
    return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE',
      'The "options" argument must be of type object. Received ' + jsNodeReceived(options)))
  fields.defaultValue = jsGet(options, 'defaultValue')
  const name = jsGet(options, 'name')
  if (name.kind !== 'undefined') fields.name = jsString(jsToString(name))
  return self
}

function storeName(self: JsValue): JsValue {
  const name = fieldsOf(self, '#name').name
  if (name.kind === 'string' && name.value !== '') return name
  return jsString('')
}

/** AsyncContextFrame.disable(this): delete from the current frame in place. */
function disable(self: JsValue): JsValue {
  jsContinuationFrameDelete(jsContinuationData(), self)
  return jsUndefined()
}

/** AsyncContextFrame.set(new AsyncContextFrame(this, data)). */
function enterWith(self: JsValue, data: JsValue): JsValue {
  jsSetContinuationData(jsContinuationFrameNew(jsContinuationData(), self, data))
  return jsUndefined()
}

function run(self: JsValue, args: JsValue[]): JsValue {
  const data = jsArg(args, 0)
  const rest: JsValue[] = []
  for (let i = 2; i < args.length; i++) rest.push(args[i])
  const prior = callThis(self, 'getStore', [])
  if (jsSameValue(prior, data)) return reflectApply(jsUndefined(), [jsArg(args, 1), jsNull(), jsArrayNew(rest)])
  callThis(self, 'enterWith', [data])
  try { return reflectApply(jsUndefined(), [jsArg(args, 1), jsNull(), jsArrayNew(rest)]) }
  finally { callThis(self, 'enterWith', [prior]) }
}

/** this.run(undefined, fn, ...args). */
function exit(self: JsValue, args: JsValue[]): JsValue {
  const forwarded: JsValue[] = [jsUndefined(), jsArg(args, 0)]
  for (let i = 1; i < args.length; i++) forwarded.push(args[i])
  return callThis(self, 'run', forwarded)
}

function getStore(self: JsValue): JsValue {
  const frame = jsContinuationData()
  if (!jsContinuationFrameHas(frame, self)) return fieldsOf(self, '#defaultValue').defaultValue
  return jsContinuationFrameGet(frame, self)
}

function member(row: AsyncLocalStorageMember, statics: boolean): JsValue {
  return jsSourceCallable(row.name, row.length, row.text, false, true,
    (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => {
      if (statics) return jsFault('t2p: AsyncLocalStorage.' + row.key + ' needs AsyncResource.bind and the Node async-ID lifecycle')
      if (row.key === 'name') return storeName(self)
      if (row.key === 'disable') return disable(self)
      if (row.key === 'enterWith') return enterWith(self, jsArg(args, 0))
      if (row.key === 'run') return run(self, args)
      if (row.key === 'exit') return exit(self, args)
      if (row.key === 'getStore') return getStore(self)
      return jsFault('t2p: AsyncLocalStorage.prototype.' + row.key + ' needs its original RunScope class')
    })
}

export function jsNodeAsyncLocalStorageClass(): JsValue {
  if (storageClass.kind !== 'undefined') return storageClass
  const ctor = jsSourceHostFunction('AsyncLocalStorage', asyncLocalStorageLength,
    (self: JsValue, args: JsValue[]): JsValue => jsThrowTypeError("Class constructor AsyncLocalStorage cannot be invoked without 'new'"),
    construct, asyncLocalStorageClassText)
  const proto = jsObjectNew()
  if (ctor.kind !== 'object' || proto.kind !== 'object') return jsFault('t2p: missing AsyncLocalStorage class')
  defineData(ctor.value, 'prototype', proto, false, false, false)
  for (let i = 0; i < asyncLocalStorageStatics.length; i++) {
    const row = asyncLocalStorageStatics[i]
    defineData(ctor.value, row.key, member(row, true), false, true, true)
  }
  defineData(proto.value, 'constructor', ctor, false, true, true)
  for (let i = 0; i < asyncLocalStorageMembers.length; i++) {
    const row = asyncLocalStorageMembers[i]
    if (row.accessor) defineAccessor(proto.value, row.key, member(row, false), jsUndefined(), false)
    else defineData(proto.value, row.key, member(row, false), false, true, true)
  }
  storageClass = ctor
  return ctor
}

/** The enumerable `get AsyncLocalStorage()` export of node:async_hooks. */
export function jsNodeAsyncLocalStorageExport(): JsValue {
  const row = asyncLocalStorageExport
  return jsSourceCallable(row.name, row.length, row.text, false, true,
    (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => jsNodeAsyncLocalStorageClass())
}
