'use t2 static'
// Node 24.21.0 Dotenv::ParseContent and ToObject. The upstream byte map
// materializes only the final value of each key in UTF-8 byte order.
import {JsValue, jsArg, jsObjectNew, jsSetMode, jsSourceCallable, jsString, jsThrow,
  jsTypeErrorClass, jsUndefined} from './core.ts'
import {jsNodeError, jsNodeReceived} from './node_errors.ts'
import {utf8Encode} from './utf8.ts'

declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[], low:number, high:number):string

interface Entry {key:string; bytes:number[]; value:string}

function space(code:number):boolean { return code === 32 || code === 9 || code === 10 }
function left(units:number[], low:number, high:number):number {
  while (low < high && space(units[low])) low++
  return low
}
function right(units:number[], low:number, high:number):number {
  while (high > low && space(units[high - 1])) high--
  return high
}
function seek(units:number[], low:number, high:number, code:number):number {
  while (low < high && units[low] !== code) low++
  return low
}
function byteOrder(a:number[], b:number[]):number {
  for (let i = 0; i < a.length && i < b.length; i++) if (a[i] !== b[i]) return a[i] - b[i]
  return a.length - b.length
}
// Stable merge passes keep the last assignment last within each equal-key run.
function materialize(entries:Entry[]):JsValue {
  let rows = entries
  let scratch:Entry[] = []
  for (let width = 1; width < rows.length; width *= 2) {
    for (let start = 0; start < rows.length; start += width * 2) {
      let i = start
      let j = start + width
      const middle = j < rows.length ? j : rows.length
      const end = j + width < rows.length ? j + width : rows.length
      for (let k = start; k < end; k++) {
        let selected:Entry = rows[start]
        if (i < middle && (j >= end || byteOrder(rows[i].bytes, rows[j].bytes) <= 0)) { selected = rows[i]; i++ }
        else { selected = rows[j]; j++ }
        if (scratch.length === k) scratch.push(selected)
        else scratch[k] = selected
      }
    }
    const previous = rows
    rows = scratch
    scratch = previous
  }
  const result = jsObjectNew()
  for (let i = 0; i < rows.length; i++) {
    const row = rows[i]
    if (i + 1 === rows.length || row.key !== rows[i + 1].key)
      jsSetMode(result, row.key, jsString(row.value), false)
  }
  return result
}
function quoted(units:number[], start:number, end:number, quote:number):string {
  if (quote !== 34) return utf16StringIntrinsic(units, start, end)
  const expanded:number[] = []
  for (let i = start; i < end; i++) {
    if (units[i] === 92 && i + 1 < end && units[i + 1] === 110) { expanded.push(10); i++ }
    else expanded.push(units[i])
  }
  return utf16StringIntrinsic(expanded, 0, expanded.length)
}
function parseText(text:string):JsValue {
  const source = utf16UnitsIntrinsic(text)
  const units:number[] = []
  for (let i = 0; i < source.length; i++) if (source[i] !== 13) units.push(source[i])
  const end = right(units, 0, units.length)
  let at = left(units, 0, end)
  const entries:Entry[] = []
  while (at < end) {
    if (units[at] === 10 || units[at] === 35) { at = seek(units, at, end, 10) + 1; continue }
    let mark = at
    while (mark < end && units[mark] !== 61 && units[mark] !== 10) mark++
    if (mark === end) break
    if (units[mark] === 10) { at = left(units, mark + 1, end); continue }
    let begin = left(units, at, mark)
    const stop = right(units, begin, mark)
    let key = utf16StringIntrinsic(units, begin, stop)
    at = mark + 1
    if (at === end || units[at] === 10) { entries.push({key, bytes:utf8Encode(key), value:''}); continue }
    at = left(units, at, end)
    if (key === '') continue
    if (stop - begin >= 7 && units[begin] === 101 && units[begin + 1] === 120 &&
        units[begin + 2] === 112 && units[begin + 3] === 111 && units[begin + 4] === 114 &&
        units[begin + 5] === 116 && units[begin + 6] === 32) {
      begin = left(units, begin + 7, stop)
      key = utf16StringIntrinsic(units, begin, stop)
    }
    let value = ''
    const first = at < end ? units[at] : 0
    if (first === 34 || first === 39 || first === 96) {
      const close = seek(units, at + 1, end, first)
      if (close < end) {
        value = quoted(units, at + 1, close, first)
        entries.push({key, bytes:utf8Encode(key), value})
        at = seek(units, close + 1, end, 10) + 1
        continue
      }
      const line = seek(units, at, end, 10)
      value = utf16StringIntrinsic(units, at, line)
      at = line + 1
    } else {
      const line = seek(units, at, end, 10)
      const hash = seek(units, at, line, 35)
      value = utf16StringIntrinsic(units, at, right(units, at, hash))
      at = line + 1
    }
    entries.push({key, bytes:utf8Encode(key), value})
    at = left(units, at, end)
  }
  return materialize(entries)
}

let binding:JsValue = jsUndefined()
export function jsNodeParseEnvBinding(sourceText:string):JsValue {
  if (binding.kind === 'undefined') binding = jsSourceCallable('parseEnv', 1, sourceText, true, true,
    (callee:JsValue, newTarget:JsValue, self:JsValue, args:JsValue[]):JsValue => {
      const content = jsArg(args, 0)
      if (content.kind !== 'string') return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE',
        'The "content" argument must be of type string. Received ' + jsNodeReceived(content)))
      return parseText(content.value)
    })
  return binding
}
