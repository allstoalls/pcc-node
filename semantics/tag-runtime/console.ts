'use t2 static'
import { defineDataKey, jsAdmitSymbolKeys, jsWellKnownSymbol } from './core.ts'
import { jsKeyIs } from './core.ts'

import { JsValue, JsCall, jsUndefined, jsNumber, jsString, jsGet, jsToString,
  jsToNumber, jsLogString, jsParseInt, jsParseFloat, jsObjectNew, jsPartialHostObject,
  jsFunctionWithArity, defineData, jsFault, jsThrow, jsIsCallable, jsStringSplitBuiltin } from './core.ts'
import { jsJsonStringify } from './json.ts'
import { hostStdoutText, hostStderrText, hostStdoutIsTerminal, hostStderrIsTerminal, hostProcessEnvironment } from './host_process.ts'

declare function utf16UnitsIntrinsic(text: string): number[]
declare function utf16StringIntrinsic(units: number[], low: number, high: number): string
declare function scalarAtIntrinsic(text: string, index: number): string

// A UTF-16 inspection limit can leave an unpaired high surrogate. Keep the
// selected range in code units until it has been escaped into valid text.
export function inspectPrimitive(value: JsValue, maxStringLength: number, indentation: number): string {
  return inspectPrimitiveAtBreak(value, maxStringLength, indentation, 80)
}
export function inspectPrimitiveAtBreak(value: JsValue, maxStringLength: number, indentation: number, breakLength: number): string {
  if (value.kind !== 'string') return jsLogString(value)
  const units = utf16UnitsIntrinsic(value.value)
  const end = units.length > maxStringLength ? maxStringLength : units.length
  const remaining = units.length - end
  let trailer = ''
  if (remaining > 0) trailer = `... ${remaining} more character${remaining > 1 ? 's' : ''}`
  let output = ''
  let start = 0
  if (end > 16 && end > breakLength - 4 - indentation) {
    let separator = ' +\n'
    for (let i = 0; i < indentation + 2; i++) separator += ' '
    for (let i = 0; i < end; i++) {
      if (units[i] !== 10) continue
      output += quoteUnits(units, start, i + 1)
      start = i + 1
      if (start < end) output += separator
    }
  }
  if (start < end || end === 0) output += quoteUnits(units, start, end)
  return output + trailer
}

function quoteUnits(units: number[], low: number, high: number): string {
  let single = false
  let double = false
  let template = true
  for (let i = low; i < high; i++) {
    const code = units[i]
    if (code === 39) single = true
    if (code === 34) double = true
    if (code === 96 || (code === 36 && i + 1 < high && units[i + 1] === 123)) template = false
  }
  let quote = "'"
  if (single && !double) quote = '"'
  else if (single && template) quote = '`'
  const mark = utf16UnitsIntrinsic(quote)[0]
  const hex = '0123456789ABCDEF'
  const lower = '0123456789abcdef'
  let output = quote
  let start = low
  for (let i = low; i < high; i++) {
    const code = units[i]
    if (code >= 55296 && code <= 57343) {
      if (code <= 56319 && i + 1 < high && units[i + 1] >= 56320 && units[i + 1] <= 57343) {
        i++
        continue
      }
      const top = (code - code % 256) / 256
      const bottom = code % 256
      output += utf16StringIntrinsic(units, start, i) + '\\u' +
        scalarAtIntrinsic(lower, (top - top % 16) / 16) + scalarAtIntrinsic(lower, top % 16) +
        scalarAtIntrinsic(lower, (bottom - bottom % 16) / 16) + scalarAtIntrinsic(lower, bottom % 16)
      start = i + 1
    } else if (code === mark || code === 92 || code < 32 || (code > 126 && code < 160)) {
      output += utf16StringIntrinsic(units, start, i)
      if (code === mark) output += '\\' + quote
      else if (code === 92) output += '\\\\'
      else if (code === 8) output += '\\b'
      else if (code === 9) output += '\\t'
      else if (code === 10) output += '\\n'
      else if (code === 11) output += '\\v'
      else if (code === 12) output += '\\f'
      else if (code === 13) output += '\\r'
      else output += '\\x' + scalarAtIntrinsic(hex, (code - code % 16) / 16) + scalarAtIntrinsic(hex, code % 16)
      start = i + 1
    }
  }
  return output + utf16StringIntrinsic(units, start, high) + quote
}

function jsonFormat(value: JsValue): string {
  try {
    return jsToString(jsJsonStringify(value, jsUndefined(), jsUndefined()))
  } catch (error) {
    const thrown = error as JsValue
    const name = jsGet(thrown, 'name')
    if (name.kind === 'string' && name.value === 'TypeError') {
      const message = jsGet(thrown, 'message')
      const lines = jsStringSplitBuiltin(message, jsString('\n'), jsNumber(1))
      if (jsToString(jsGet(lines, '0')) === 'Converting circular structure to JSON') return '[Circular]'
    }
    jsThrow(thrown)
    return ''
  }
}

function stringFormat(value: JsValue): string {
  if (value.kind !== 'object') return jsLogString(value)
  // Node checks the selected toString before conversion. Full prototype and
  // Symbol.toPrimitive classification remains part of object inspection.
  const selected = jsGet(value, 'toString')
  if (jsIsCallable(selected)) {
    for (let i = 0; i < value.value.props.length; i++) {
      if (jsKeyIs(value.value.props[i].key, 'toString')) return jsToString(value)
    }
  }
  jsFault('t2p: console %s of this object requires the source inspection protocol')
  return ''
}

/** Node formatWithOptions for admitted values, after all call arguments have
 * evaluated. Conversion failures prevent the single eventual stream write. */
export function jsConsoleFormat(args: JsValue[]): string {
  if (args.length === 0) return ''
  const first = args[0]
  let output = ''
  let argument = 0
  if (first.kind === 'string' && args.length > 1) {
    const units = utf16UnitsIntrinsic(first.value)
    let start = 0
    argument = 1
    for (let i = 0; i + 1 < units.length; i++) {
      if (units[i] !== 37) continue
      const code = units[i + 1]
      if (code === 37) {
        output += utf16StringIntrinsic(units, start, i) + '%'
        start = i + 2
      } else if (argument < args.length) {
        let replacement = ''
        let matched = true
        const value = args[argument]
        if (code === 115) replacement = stringFormat(value)
        else if ((code === 100 || code === 105 || code === 102) && value.kind === 'symbol') replacement = 'NaN'
        else if (code === 100) replacement = jsLogString(jsNumber(jsToNumber(value)))
        else if (code === 105) replacement = jsLogString(jsNumber(jsParseInt(jsToString(value), jsUndefined())))
        else if (code === 102) replacement = jsLogString(jsNumber(jsParseFloat(jsToString(value))))
        else if (code === 106) replacement = jsonFormat(value)
        else if (code === 111 || code === 79) replacement = inspectPrimitive(value, 10000, 0)
        else if (code !== 99) matched = false
        if (matched) {
          output += utf16StringIntrinsic(units, start, i) + replacement
          start = i + 2
          argument++
        }
      }
      i++
    }
    output += utf16StringIntrinsic(units, start, units.length)
  }
  for (; argument < args.length; argument++) {
    if (argument > 0) output += ' '
    output += jsLogString(args[argument])
  }
  return output
}

function stdout(self: JsValue, args: JsValue[]): JsValue {
  checkColorProfile(args, false)
  hostStdoutText(jsConsoleFormat(args) + '\n')
  return jsUndefined()
}
function stderr(self: JsValue, args: JsValue[]): JsValue {
  checkColorProfile(args, true)
  hostStderrText(jsConsoleFormat(args) + '\n')
  return jsUndefined()
}
/** formatWithOptions styles only what it inspects: string arguments are written
 * as they are, so a call of strings without %o and %O has no styled part. */
function unstyledText(args: JsValue[]): boolean {
  for (let i = 0; i < args.length; i++) if (args[i].kind !== 'string') return false
  if (args.length < 2) return true
  const format = utf16UnitsIntrinsic(jsToString(args[0]))
  for (let i = 0; i + 1 < format.length; i++) if (format[i] === 37) {
    i++
    if (format[i] === 111 || format[i] === 79) return false
  }
  return true
}
function checkColorProfile(args: JsValue[], errorStream: boolean): void {
  // The native single-string fast path does not inspect color options.
  if (args.length === 1 && args[0].kind === 'string') return
  checkColorTerminal(errorStream, unstyledText(args))
}
function checkColorTerminal(errorStream: boolean, unstyled: boolean): void {
  const force = hostProcessEnvironment('FORCE_COLOR')
  if (force.present) {
    if (force.value === '' || force.value === '1' || force.value === 'true' || force.value === '2' || force.value === '3')
      jsFault('t2p: console color formatting/warnings require the original Node terminal policy')
    return
  }
  const terminal = errorStream ? hostStderrIsTerminal() : hostStdoutIsTerminal()
  if (!terminal || unstyled) return
  if (hostProcessEnvironment('NODE_DISABLE_COLORS').present || hostProcessEnvironment('NO_COLOR').present) return
  const term = hostProcessEnvironment('TERM')
  if (term.present && term.value === 'dumb') return
  jsFault('t2p: console color formatting/warnings require the original Node terminal policy')
}
export function jsDefaultConsoleInspectOptions(): JsValue {
  checkColorTerminal(false, false)
  return jsObjectNew()
}
function boundMethod(name: string, call: JsCall): JsValue {
  const value = jsFunctionWithArity(name, 0, call)
  // Native bound functions have an anonymous native source representation;
  // their public name and length descriptors are independent of that text.
  if (value.kind === 'object') value.value.internal = { kind: 'builtin_function', name: '', call }
  return value
}

let consoleValue: JsValue = { kind: 'undefined' }
export function jsNodeConsole(): JsValue {
  if (consoleValue.kind === 'undefined') consoleValue = jsCreateNodeConsole(false)
  return consoleValue
}

export function jsCreateNodeConsole(withConstructor: boolean): JsValue {
  const parent = jsObjectNew()
  const value = jsPartialHostObject(parent, 'Node console', [
    'dir', 'time', 'timeEnd', 'timeLog', 'trace', 'assert', 'clear', 'count',
    'countReset', 'group', 'groupEnd', 'dirxml', 'groupCollapsed',
    '_stdoutErrorHandler', '_stderrErrorHandler', '_ignoreErrors', '_times',
    'profile', 'profileEnd', 'timeStamp', 'context', 'createTask',
    '_stdout', '_stderr'])
  if (!withConstructor && value.kind === 'object' && value.value.internal.kind === 'host_object') {
    value.value.internal.blockedKeys.push('Console'); value.value.internal.blockedKeys.push('table')
  }
  if (value.kind !== 'object') return jsFault('t2p: missing source console object')
  jsAdmitSymbolKeys(value, [jsWellKnownSymbol('toPrimitive'), jsWellKnownSymbol('toStringTag')])
  defineDataKey(value.value, jsWellKnownSymbol('toStringTag'), jsString('console'), false, false, true)
  defineData(value.value, 'log', boundMethod('log', stdout), true, true, true)
  defineData(value.value, 'info', boundMethod('info', stdout), true, true, true)
  defineData(value.value, 'debug', boundMethod('debug', stdout), true, true, true)
  defineData(value.value, 'warn', boundMethod('warn', stderr), true, true, true)
  defineData(value.value, 'error', boundMethod('error', stderr), true, true, true)
  return value
}
