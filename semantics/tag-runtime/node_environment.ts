'use t2 static'

import { type JsValue, jsUndefined, jsString, jsToString, jsObjectNew, jsThrow, jsTypeErrorClass } from './core.ts'
import { jsNodeError } from './node_errors.ts'
import { hostProcessEnvironment, hostProcessEnvironmentNames, hostProcessEnvironmentSet, hostProcessEnvironmentDelete } from './host_process.ts'

declare function utf16UnitsIntrinsic(text: string): number[]
declare function utf16StringIntrinsic(units: number[], low: number, high: number): string

function nativeText(text: string): string {
  const units = utf16UnitsIntrinsic(text)
  for (let i = 0; i < units.length; i++) if (units[i] === 0) return utf16StringIntrinsic(units, 0, i)
  return text
}

function read(key: JsValue): JsValue {
  if (key.kind !== 'string') return jsUndefined()
  const result = hostProcessEnvironment(nativeText(key.value))
  return result.present ? jsString(result.value) : jsUndefined()
}

function write(key: JsValue, value: JsValue): void {
  // Native key conversion precedes value conversion, even for Symbols and
  // names the POSIX provider cannot store. Embedded NUL selects the prefix.
  const name = nativeText(jsToString(key))
  const text = nativeText(jsToString(value))
  hostProcessEnvironmentSet(name, text)
}

function remove(key: JsValue): boolean {
  if (key.kind === 'string') hostProcessEnvironmentDelete(nativeText(key.value))
  return true
}

function define(key: JsValue, value: JsValue, valid: boolean, accessor: boolean): void {
  if (accessor) {
    jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_OBJECT_DEFINE_PROPERTY', "'process.env' does not accept an accessor(getter/setter) descriptor"))
    return
  }
  if (!valid) {
    jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_OBJECT_DEFINE_PROPERTY', "'process.env' only accepts a configurable, writable, and enumerable data descriptor"))
    return
  }
  write(key, value)
}

export function jsNodeEnvironment(): JsValue {
  const prototype = jsObjectNew()
  const value = jsObjectNew()
  if (prototype.kind === 'object' && value.kind === 'object') {
    // Node has a distinct native prototype with a nonenumerable constructor.
    // Its value/construct behavior needs independent original native evidence.
    prototype.value.props.push({ key: jsString('constructor'), value: jsUndefined(), getter: jsUndefined(), setter: jsUndefined(), accessor: false, enumerable: false, writable: true, configurable: true, unimplemented: 'Node environment constructor' })
    value.value.proto = prototype
    value.value.internal = { kind: 'environment', read, write, remove, keys: (enumerableOnly: boolean): string[] => hostProcessEnvironmentNames(), define }
  }
  return value
}
