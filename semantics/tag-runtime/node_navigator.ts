'use t2 static'
// Node's lazy Navigator is a separate owner from the renderer's Web Navigator.
import { type JsValue, jsUndefined, jsString, jsGet, jsObjectValue, newObject, jsSameValue, jsSourceCallable,
  defineAccessor, defineData, jsThrowTypeError, jsFault } from './core.ts'
import { navigatorConstructorText, navigatorGetters, navigatorUserAgent, type NodeNavigatorGetter } from './node_navigator_metadata.ts'
import { hostProcessPlatform } from './host_process.ts'

let instance: JsValue = jsUndefined()
let constructor: JsValue = jsUndefined()

function member(row: NodeNavigatorGetter): JsValue {
  return jsSourceCallable(row.name, row.length, row.text, false, true,
    (callee:JsValue, newTarget:JsValue, self:JsValue, args:JsValue[]):JsValue => {
      if (!jsSameValue(self, instance)) return jsThrowTypeError(row.brandError)
      if (row.key === 'userAgent') return jsString(navigatorUserAgent)
      if (row.key === 'platform') {
        const family = hostProcessPlatform()
        if (family === 'macos') return jsString('MacIntel')
        if (family === 'windows') return jsString('Win32')
      }
      return jsFault('t2p: Node navigator.' + row.key + ' needs its executing host provider')
    })
}

export function jsNodeNavigator(asConstructor: boolean): JsValue {
  if (constructor.kind === 'undefined') {
    constructor = jsSourceCallable('Navigator', 0, navigatorConstructorText, true, true,
      (callee:JsValue, newTarget:JsValue, self:JsValue, args:JsValue[]):JsValue => {
        return jsThrowTypeError(newTarget.kind === 'undefined' ? "Class constructor Navigator cannot be invoked without 'new'" : 'Illegal constructor')
      })
    const proto = jsGet(constructor, 'prototype')
    if (constructor.kind !== 'object' || proto.kind !== 'object') return jsFault('t2p: missing Navigator prototype')
    defineData(constructor.value, 'prototype', proto, false, false, false)
    const rows = navigatorGetters()
    for (let i = 0; i < rows.length; i++) defineAccessor(proto.value, rows[i].key, member(rows[i]), jsUndefined(), true)
    instance = jsObjectValue(newObject(proto, {kind:'ordinary'}))
  }
  return asConstructor ? constructor : instance
}
