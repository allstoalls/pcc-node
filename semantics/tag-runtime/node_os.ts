'use t2 static'

// The release profile of Node 22.22.3 lib/os.js. This is a source-runtime
// module acquisition function, not an admission rule for an import spelling.
// The builtin module registrar must call it when the original os module is
// initialized; later release calls share that module's captured OS snapshot.
import { type JsValue, jsString, jsHostObject, objectPrototype,
  jsSourceCallable, defineData, defineDataKey, jsWellKnownSymbol,
  jsAdmitSymbolKeys, jsFault } from './core.ts'
import { hostOperatingSystemRelease } from './host_process.ts'

let moduleValue: JsValue = { kind: 'undefined' }

export function jsNodeOs(): JsValue {
  if (moduleValue.kind !== 'undefined') return moduleValue
  // Node's _getOSInformation() executes at module initialization. In
  // particular, do not defer this observation to the first release() call.
  const release = hostOperatingSystemRelease()
  const value = jsHostObject({ kind: 'object', value: objectPrototype }, 'Node os',
    ['release', 'constructor', 'toString', 'valueOf', 'hasOwnProperty', 'propertyIsEnumerable', 'isPrototypeOf', '__proto__'], false)
  if (value.kind !== 'object') return jsFault('t2p: missing Node os object')
  jsAdmitSymbolKeys(value, [jsWellKnownSymbol('toPrimitive'), jsWellKnownSymbol('toStringTag')])
  const getOSRelease = jsSourceCallable('getOSRelease', 0, '() => release', false, true,
    (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => jsString(release))
  const primitive = jsSourceCallable('', 0, '() => getOSRelease()', false, true,
    (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => jsString(release))
  if (getOSRelease.kind !== 'object') return jsFault('t2p: missing Node os release function')
  // This hook calls the lexical original, not the mutable module.release.
  defineDataKey(getOSRelease.value, jsWellKnownSymbol('toPrimitive'), primitive, true, true, true)
  defineData(value.value, 'release', getOSRelease, true, true, true)
  moduleValue = value
  return value
}
