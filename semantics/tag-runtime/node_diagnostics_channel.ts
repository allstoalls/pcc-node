'use t2 static'

import {
  type JsValue, jsArg, jsBoolean, jsCall, jsConstruct, jsDefine, jsDefineAccessor, jsDefineMethod,
  jsFunctionWithArity, jsGet, jsMapClass, jsObjectValue, jsPartialHostObject,
  jsThrow, jsTypeErrorClass, jsUndefined, jsWeakRefClass, objectPrototype,
} from './core.ts'
import { jsNodeError, jsNodeReceived } from './node_errors.ts'

// Capture the runtime's Map and WeakRef methods before application code runs.
// Node's inactive registry keys by string value or symbol identity.
const mapClass = jsMapClass()
const registry = jsConstruct(mapClass, [])
const mapPrototype = jsGet(mapClass, 'prototype')
const mapGet = jsGet(mapPrototype, 'get')
const mapSet = jsGet(mapPrototype, 'set')
const weakClass = jsWeakRefClass()
const deref = jsGet(jsGet(weakClass, 'prototype'), 'deref')

function findChannel(name: JsValue): JsValue {
  const ref = jsCall(mapGet, registry, [name])
  if (ref.kind === 'undefined') return ref
  return jsCall(deref, ref, [])
}

const inactivePrototype = jsPartialHostObject(jsObjectValue(objectPrototype), 'Node Channel.prototype',
  ['constructor', 'subscribe', 'bindStore', 'runStores'])
let diagnosticsModule: JsValue = jsUndefined()

function channel(self: JsValue, args: JsValue[]): JsValue {
  const name = jsArg(args, 0)
  const prior = findChannel(name)
  if (prior.kind !== 'undefined') return prior
  if (name.kind !== 'string' && name.kind !== 'symbol')
    return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE',
      'The "channel" argument must be one of type string or symbol. Received ' + jsNodeReceived(name)))
  // The native-channel index belongs to Node's native subscriber table.
  const value = jsPartialHostObject(inactivePrototype, 'Node Channel', ['_index'])
  jsDefine(value, '_subscribers', jsUndefined())
  jsDefine(value, '_stores', jsUndefined())
  jsDefine(value, 'name', name)
  jsCall(mapSet, registry, [name, jsConstruct(weakClass, [value])])
  return value
}

export function jsElectronNodeDiagnosticsChannelModule(): JsValue {
  if (diagnosticsModule.kind === 'undefined') {
    const inactive = (self: JsValue, args: JsValue[]): JsValue => jsBoolean(false)
    jsDefineAccessor(inactivePrototype, 'hasSubscribers', jsFunctionWithArity('get hasSubscribers', 0, inactive), jsUndefined(), false)
    jsDefineMethod(inactivePrototype, 'publish', jsFunctionWithArity('publish', 0, (self: JsValue, args: JsValue[]): JsValue => jsUndefined()))
    jsDefineMethod(inactivePrototype, 'unsubscribe', jsFunctionWithArity('unsubscribe', 0, inactive))
    jsDefineMethod(inactivePrototype, 'unbindStore', jsFunctionWithArity('unbindStore', 0, inactive))
    const value = jsPartialHostObject(jsObjectValue(objectPrototype), 'node:diagnostics_channel',
      ['subscribe', 'unsubscribe', 'tracingChannel', 'Channel'])
    jsDefine(value, 'channel', jsFunctionWithArity('channel', 1, channel))
    jsDefine(value, 'hasSubscribers', jsFunctionWithArity('hasSubscribers', 1, (self: JsValue, args: JsValue[]): JsValue => {
      const found = findChannel(jsArg(args, 0))
      return found.kind === 'undefined' ? jsBoolean(false) : jsGet(found, 'hasSubscribers')
    }))
    diagnosticsModule = value
  }
  return diagnosticsModule
}
