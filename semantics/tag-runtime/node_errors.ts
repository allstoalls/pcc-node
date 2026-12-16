'use t2 static'
import { jsAdmitSymbolKeys, jsWellKnownSymbol, jsSymbolText } from './core.ts'

import { type JsValue, jsUndefined, jsString, jsToString, jsGet, jsIn, jsTruthy, jsTypeof,
  jsObjectNew, jsErrorNew, jsHostObject, jsFunctionWithArity, defineData, defineAccessor,
  jsFault, jsThrow, jsSet, jsErrorClass, jsTypeErrorClass, jsRangeErrorClass } from './core.ts'
import { jsJsonStringify } from './json.ts'

declare function utf16UnitsIntrinsic(text: string): number[]
declare function utf16StringIntrinsic(units: number[], low: number, high: number): string

interface ErrorPrototype { code: string; base: JsValue; value: JsValue }
const prototypes: ErrorPrototype[] = []

/** Node's coded error classes preserve the original code in toString even
 * after the public code field changes. Stack capture remains a named boundary. */
export function jsNodeError(base: JsValue, code: string, message: string): JsValue {
  let proto: JsValue = jsUndefined()
  for (let i = 0; i < prototypes.length; i++) {
    if (prototypes[i].code === code && prototypes[i].base === base) proto = prototypes[i].value
  }
  if (proto.kind === 'undefined') {
    const parent = jsObjectNew()
    const child = jsObjectNew()
    if (parent.kind !== 'object' || child.kind !== 'object') return jsFault('t2p: missing Node error prototype')
    parent.value.proto = jsGet(base, 'prototype')
    child.value.proto = parent
    defineAccessor(parent.value, 'constructor', jsFunctionWithArity('get constructor', 0, (self: JsValue, args: JsValue[]): JsValue => base), jsUndefined(), false)
    defineAccessor(child.value, 'constructor', jsFunctionWithArity('get constructor', 0, (self: JsValue, args: JsValue[]): JsValue => base), jsUndefined(), false)
    defineData(parent.value, 'toString', jsFunctionWithArity('toString', 0, (self: JsValue, args: JsValue[]): JsValue => {
      return jsString(`${jsToString(jsGet(self, 'name'))} [${code}]: ${jsToString(jsGet(self, 'message'))}`)
    }), false, true, true)
    proto = child
    prototypes.push({ code, base, value: child })
  }
  const error = jsErrorNew(base, message)
  if (error.kind !== 'object') return jsFault('t2p: missing Node error value')
  // The system-error fields (fs.watch errors add filename), then and toJSON
  // are absent on a coded error
  // natively. Naming them lets a generic handler, Promise resolution and
  // JSON.stringify read undefined instead of meeting the boundary.
  const keys = ['message', 'code', 'name', 'toString', 'constructor', 'cause', 'valueOf', 'hasOwnProperty', 'propertyIsEnumerable', 'path', 'dest', 'syscall', 'errno', 'filename', 'then', 'toJSON']
  if (code === 'ERR_INVALID_FILE_URL_PATH' || code === 'ERR_INVALID_URL') keys.push('input')
  if (code === 'ERR_INVALID_URL') keys.push('base')
  const guarded = jsHostObject(proto, 'Node coded error', keys, true)
  if (guarded.kind !== 'object') return jsFault('t2p: missing Node error property policy')
  error.value.proto = proto
  jsAdmitSymbolKeys(guarded, [jsWellKnownSymbol('toPrimitive'), jsWellKnownSymbol('toStringTag')])
  error.value.internal = guarded.value.internal
  error.value.builtinTag = 'Error'
  defineData(error.value, 'code', jsString(code), true, true, true)
  return error
}

/** Native C++ errors keep the ordinary prototype and Error.toString, with an
 * enumerable own code; they are distinct from internal/errors JS subclasses. */
export function jsNodeNativeError(base: JsValue, code: string, message: string): JsValue {
  const error=jsErrorNew(base,message)
  if(error.kind!=='object')return jsFault('t2p: missing native Node error storage')
  defineData(error.value,'code',jsString(code),true,true,true)
  return error
}

/** The original internal/errors primitive/type description, before a
 * frontend erases its source value. Full object inspect remains independent. */
export function jsNodeReceived(value: JsValue): string {
  if (value.kind === 'undefined' || value.kind === 'null') return jsToString(value)
  if (value.kind === 'symbol') return `type symbol (${jsSymbolText(value.value)})`
  if (value.kind === 'boolean') return `type boolean (${jsToString(value)})`
  // Node 24's determineSpecificType spells a BigInt in full with its n suffix.
  if (value.kind === 'bigint') return `type bigint (${jsToString(value)}n)`
  if (value.kind === 'number') {
    if (value.value === 0 && 1 / value.value < 0) return 'type number (-0)'
    return `type number (${jsToString(value)})`
  }
  if (value.kind === 'string') {
    const units = utf16UnitsIntrinsic(value.value)
    const text = units.length > 28 ? utf16StringIntrinsic(units, 0, 25) + '...' : value.value
    const selected = utf16UnitsIntrinsic(text)
    let quote = false
    for (let i = 0; i < selected.length; i++) if (selected[i] === 39) quote = true
    if (!quote) return `type string ('${text}')`
    const encoded = jsJsonStringify(jsString(text), jsUndefined(), jsUndefined())
    return `type string (${jsToString(encoded)})`
  }
  if (jsTypeof(value) === 'function') return `function ${jsToString(jsGet(value, 'name'))}`
  // Preserve the three original property reads: a user getter can return a
  // different constructor each time, and the in operation can itself throw.
  if (jsTruthy(jsGet(value, 'constructor')) && jsIn(jsGet(value, 'constructor'), jsString('name'))) {
    return `an instance of ${jsToString(jsGet(jsGet(value, 'constructor'), 'name'))}`
  }
  jsFault('t2p: Node error received-value inspection for this object is not translated yet')
  return ''
}

/** ERR_OUT_OF_RANGE's received value: internal/errors addNumericalSeparator,
 * applied to the rendered text of an integer beyond 2**32, else inspect's
 * number text (which keeps the sign of -0). Exponent forms are grouped the
 * same way natively. */
export function jsNodeRangeReceived(value: number): string {
  if (value === 0 && 1 / value < 0) return '-0'
  const text = jsToString({ kind: 'number', value })
  if (value % 1 !== 0 || (value <= 4294967296 && value >= -4294967296)) return text
  const units = utf16UnitsIntrinsic(text)
  const start = units[0] === 45 ? 1 : 0
  let out = ''
  let i = units.length
  for (; i >= start + 4; i -= 3) out = '_' + utf16StringIntrinsic(units, i - 3, i) + out
  return utf16StringIntrinsic(units, 0, i) + out
}

/** internal/validators.validateInteger: no numeric coercion, and the integer
 * check precedes the selected inclusive range. */
export function jsNodeValidateInteger(value: JsValue, name: string, min: number, max: number): number {
  if (value.kind !== 'number') {
    jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE', `The "${name}" argument must be of type number. Received ${jsNodeReceived(value)}`))
    return 0
  }
  const number = value.value
  if (number !== number || number === 1 / 0 || number === -1 / 0 || number % 1 !== 0) {
    jsThrow(jsNodeError(jsRangeErrorClass(), 'ERR_OUT_OF_RANGE', `The value of "${name}" is out of range. It must be an integer. Received ${jsNodeRangeReceived(number)}`))
  } else if (number < min || number > max) {
    jsThrow(jsNodeError(jsRangeErrorClass(), 'ERR_OUT_OF_RANGE', `The value of "${name}" is out of range. It must be >= ${min} && <= ${max}. Received ${jsNodeRangeReceived(number)}`))
  }
  return number
}

let systemErrorPrototype: JsValue = jsUndefined()
// then and toJSON are absent natively: Promise resolution and JSON.stringify probe them.
const systemErrorKeys: string[] = ['message', 'code', 'name', 'toString', 'info', 'errno', 'syscall', 'path', 'dest', 'cause', 'valueOf', 'hasOwnProperty', 'propertyIsEnumerable', 'then', 'toJSON']
function systemErrorGuard(proto: JsValue, label: string): JsValue {
  const guarded = jsHostObject(proto, label, systemErrorKeys, true)
  jsAdmitSymbolKeys(guarded, [jsWellKnownSymbol('toPrimitive'), jsWellKnownSymbol('toStringTag')])
  return guarded
}
// HideStackFramesError -> NodeError -> SystemError -> Error: the original
// depth, with every unobserved class slot kept behind the property policy.
function systemErrorChain(): JsValue {
  if (systemErrorPrototype.kind !== 'undefined') return systemErrorPrototype
  let parent = jsGet(jsErrorClass(), 'prototype')
  for (let depth = 0; depth < 3; depth++) {
    const level = systemErrorGuard(parent, 'Node system error prototype')
    if (level.kind !== 'object') return jsFault('t2p: missing Node system error prototype')
    if (depth === 0) defineData(level.value, 'toString', jsFunctionWithArity('toString', 0, (self: JsValue, args: JsValue[]): JsValue => {
      return jsString(`${jsToString(jsGet(self, 'name'))} [${jsToString(jsGet(self, 'code'))}]: ${jsToString(jsGet(self, 'message'))}`)
    }), false, true, true)
    parent = level
  }
  systemErrorPrototype = parent
  return parent
}

/** internal/errors SystemError raised through a HideStackFrames class: own
 * code, name and message, the live context object as `info`, and accessors
 * over that context. The internal class identity, stack capture, inspection
 * and Buffer-valued path assignment remain named boundaries. */
export function jsNodeSystemError(key: string, prefix: string, code: string, reason: string, path: string, syscall: string, errno: number): JsValue {
  const proto = systemErrorChain()
  const error = jsErrorNew(jsErrorClass(), `${prefix}: ${syscall} returned ${code} (${reason}) ${path}`)
  const context = jsObjectNew()
  const guarded = systemErrorGuard(proto, 'Node system error')
  if (error.kind !== 'object' || context.kind !== 'object' || guarded.kind !== 'object') return jsFault('t2p: missing Node system error storage')
  defineData(context.value, 'code', jsString(code), true, true, true)
  defineData(context.value, 'message', jsString(reason), true, true, true)
  defineData(context.value, 'path', jsString(path), true, true, true)
  defineData(context.value, 'syscall', jsString(syscall), true, true, true)
  defineData(context.value, 'errno', { kind: 'number', value: errno }, true, true, true)
  error.value.proto = proto
  error.value.internal = guarded.value.internal
  error.value.builtinTag = 'Error'
  defineData(error.value, 'code', jsString(key), true, true, true)
  defineData(error.value, 'name', jsString('SystemError'), false, true, true)
  defineData(error.value, 'info', context, true, false, true)
  defineAccessor(error.value, 'errno',
    jsFunctionWithArity('get', 0, (self: JsValue, args: JsValue[]): JsValue => jsGet(context, 'errno')),
    jsFunctionWithArity('set', 1, (self: JsValue, args: JsValue[]): JsValue => { jsSet(context, 'errno', args.length > 0 ? args[0] : jsUndefined()); return jsUndefined() }), true)
  defineAccessor(error.value, 'syscall',
    jsFunctionWithArity('get', 0, (self: JsValue, args: JsValue[]): JsValue => jsGet(context, 'syscall')),
    jsFunctionWithArity('set', 1, (self: JsValue, args: JsValue[]): JsValue => { jsSet(context, 'syscall', args.length > 0 ? args[0] : jsUndefined()); return jsUndefined() }), true)
  defineAccessor(error.value, 'path',
    jsFunctionWithArity('get', 0, (self: JsValue, args: JsValue[]): JsValue => {
      const value = jsGet(context, 'path')
      if (value.kind === 'undefined' || value.kind === 'null' || value.kind === 'string') return value
      return jsFault('t2p: Node system error path conversion requires its original value protocol')
    }),
    jsFunctionWithArity('set', 1, (self: JsValue, args: JsValue[]): JsValue => {
      if (args.length > 0 && jsTruthy(args[0])) return jsFault('t2p: Node system error path assignment requires the original Buffer protocol')
      jsSet(context, 'path', jsUndefined())
      return jsUndefined()
    }), true)
  return error
}
