'use t2 static'
// Synchronous AsyncResource callbacks for Node with user hooks outside the
// admitted surface. The async-ID allocator belongs to the Node scheduler; the
// context_frame slot holds AsyncContextFrame.current() at construction.
import {type JsValue, type JsObject, jsUndefined, jsArg, jsObjectNew, jsObjectPrototype,
  jsSymbolDescribed, jsSameValue, jsSourceCallable, jsSourceHostFunction,
  jsThrow, jsThrowTypeError, jsTypeErrorClass, jsFault, defineData, jsArrayNew,
  reflectApply, jsContinuationData, jsExchangeContinuationData, jsSetContinuationData} from './core.ts'
import {jsNodeNativeError, jsNodeReceived} from './node_errors.ts'
import {type AsyncResourceMethod, asyncResourceMethods, asyncResourceBind, asyncResourceClassText,
  executionResourceText, asyncResourceSlotNames} from './node_async_resource_metadata.ts'

const slots: JsValue[] = []
for (let i = 0; i < asyncResourceSlotNames.length; i++) slots.push(jsSymbolDescribed(asyncResourceSlotNames[i]))
const slotBoundary = 'AsyncResource native async context'
let currentResource: JsValue = jsUndefined()
let resourceClass: JsValue = jsUndefined()
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
const frames = weakMapNewIntrinsic<JsObject,JsValue>()

function constructResource(self: JsValue, args: JsValue[]): JsValue {
  const type = jsArg(args, 0)
  if (type.kind !== 'string') return jsThrow(jsNodeNativeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE',
    'The "type" argument must be of type string. Received ' + jsNodeReceived(type)))
  if (jsArg(args, 1).kind !== 'undefined') return jsFault('t2p: AsyncResource options need the Node async-ID lifecycle')
  if (self.kind !== 'object' || self.value.internal.kind !== 'ordinary' || !self.value.extensible)
    return jsFault('t2p: AsyncResource needs its original extensible receiver')
  // A subtype can install one of these Symbols on its prototype. Assigning an
  // opaque frame or ID through an inherited setter would expose its value.
  let cursor: JsValue = self
  while (cursor.kind === 'object') {
    if (cursor.value.internal.kind === 'proxy') return jsFault('t2p: AsyncResource slot initialization on a Proxy needs native context')
    for (let j = 0; j < cursor.value.props.length; j++) {
      for (let i = 0; i < slots.length; i++)
        if (jsSameValue(cursor.value.props[j].key, slots[i])) return jsFault('t2p: AsyncResource inherited slots need native context')
    }
    cursor = jsObjectPrototype(cursor.value)
  }
  for (let i = 0; i < slots.length; i++) {
    self.value.props.push({key:slots[i], value:jsUndefined(), getter:jsUndefined(), setter:jsUndefined(),
      accessor:false, writable:true, enumerable:true, configurable:true, unimplemented:slotBoundary})
  }
  weakMapSetIntrinsic(frames, self.value, jsContinuationData())
  return self
}

function runInScope(self: JsValue, args: JsValue[]): JsValue {
  let original = 0
  if (self.kind === 'object') {
    for (let j = 0; j < self.value.props.length; j++) {
      const p = self.value.props[j]
      if (p.unimplemented === slotBoundary && !p.accessor)
        for (let i = 0; i < slots.length; i++) if (jsSameValue(slots[i], p.key)) original++
    }
  }
  if (original !== slots.length || self.kind !== 'object' || !weakMapHasIntrinsic(frames, self.value))
    return jsFault('t2p: AsyncResource borrowed or replaced slots need native async context')
  const tail: JsValue[] = []
  for (let i = 2; i < args.length; i++) tail.push(args[i])
  const prior = currentResource
  currentResource = self
  const priorFrame = jsExchangeContinuationData(weakMapGetIntrinsic(frames, self.value, jsUndefined()))
  try { return reflectApply(jsUndefined(), [jsArg(args, 0), jsArg(args, 1), jsArrayNew(tail)]) }
  finally { jsSetContinuationData(priorFrame); currentResource = prior }
}

function method(row: AsyncResourceMethod, onPrototype: boolean): JsValue {
  return jsSourceCallable(row.name, row.length, row.text, false, true,
    (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => {
      if (onPrototype && row.name === 'runInAsyncScope') return runInScope(self, args)
      return jsFault('t2p: AsyncResource.' + row.name + ' needs the Node async-ID or hook lifecycle')
    })
}

export function jsNodeAsyncResourceClass(): JsValue {
  if (resourceClass.kind !== 'undefined') return resourceClass
  const ctor = jsSourceHostFunction('AsyncResource', 1,
    (self: JsValue, args: JsValue[]): JsValue => jsThrowTypeError("Class constructor AsyncResource cannot be invoked without 'new'"),
    constructResource, asyncResourceClassText)
  const proto = jsObjectNew()
  if (ctor.kind !== 'object' || proto.kind !== 'object') return jsFault('t2p: missing AsyncResource class')
  defineData(ctor.value, 'prototype', proto, false, false, false)
  defineData(ctor.value, 'bind', method(asyncResourceBind, false), false, true, true)
  defineData(proto.value, 'constructor', ctor, false, true, true)
  for (let i = 0; i < asyncResourceMethods.length; i++) {
    const row = asyncResourceMethods[i]
    defineData(proto.value, row.name, method(row, true), false, true, true)
  }
  resourceClass = ctor
  return ctor
}

export function jsNodeCurrentResourceFunction(): JsValue {
  return jsSourceCallable('executionAsyncResource', 0, executionResourceText, true, true,
    (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => {
      if (currentResource.kind === 'undefined') return jsFault('t2p: executionAsyncResource outside a synchronous resource callback needs the Node scheduler')
      return currentResource
    })
}
