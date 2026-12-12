'use t2 static'
// Named util.inspect for the Electron-as-Node Host. Its source representation
// comes from the selected native callable; execution uses translated code.
import {JsValue, jsArg, jsFault, jsFunctionPropertyBoundary, jsSourceCallable,
  jsString, jsUndefined, jsGet, ownKeys} from './core.ts'
import {inspectPrimitive} from './console.ts'

let inspect: JsValue = jsUndefined()

interface InspectOptions {
  depth: number
  maxArrayLength: number
  maxStringLength: number
}

function inspectionLimit(input: JsValue, key: string): number {
  if (input.kind === 'null') return 1 / 0
  if (input.kind === 'number' && input.value >= 0 && (input.value % 1 === 0 || input.value === 1 / 0))
    return input.value
  jsFault('t2p: util.inspect requires a nonnegative integral or null ' + key)
  return 0
}

function inspectOptions(input: JsValue): InspectOptions {
  const options: InspectOptions = {depth: 2, maxArrayLength: 100, maxStringLength: 10000}
  if (input.kind === 'undefined' || input.kind === 'null' || (input.kind === 'boolean' && !input.value)) return options
  if (input.kind !== 'object') {
    jsFault('t2p: util.inspect requires its original legacy option semantics')
    return options
  }
  const keys = ownKeys(input)
  for (let i = 0; i < keys.length; i++) {
    const key = keys[i]
    if (key === 'depth') options.depth = inspectionLimit(jsGet(input, key), key)
    else if (key === 'maxArrayLength') options.maxArrayLength = inspectionLimit(jsGet(input, key), key)
    else if (key === 'maxStringLength') options.maxStringLength = inspectionLimit(jsGet(input, key), key)
    else if (key === 'showHidden' || key === 'colors' || key === 'customInspect' || key === 'showProxy' ||
             key === 'breakLength' || key === 'compact' || key === 'sorted' || key === 'getters' ||
             key === 'numericSeparator' || key === 'stylize') {
      jsFault('t2p: util.inspect option requires its Node formatting policy: ' + key)
    }
    // Node retains unrecognized options for custom inspectors without reading them.
  }
  return options
}

function inspectCall(callee: JsValue, newTarget: JsValue, receiver: JsValue, args: JsValue[]): JsValue {
  if (args.length > 2)
    return jsFault('t2p: util.inspect options require the Node inspection options protocol')
  const options = inspectOptions(jsArg(args, 1))
  const value = jsArg(args, 0)
  if (value.kind === 'object') return jsFault('t2p: util.inspect object requires its Node formatter')
  return jsString(inspectPrimitive(value, options.maxStringLength, 0))
}

export function jsNodeInspectBinding(sourceText: string): JsValue {
  if (inspect.kind === 'undefined') {
    inspect = jsSourceCallable('inspect', 2, sourceText, true, true, inspectCall)
    jsFunctionPropertyBoundary(inspect, 'util.inspect', ['custom', 'defaultOptions', 'colors', 'styles'])
  }
  return inspect
}
