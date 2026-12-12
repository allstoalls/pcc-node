'use t2 static'
// node:stream for Electron 44.7.0 run as Node 24.21.0 (the Harness backend):
// Readable is Node 24.21's constructor function `function Readable(options)`,
// whose [[Prototype]] is Stream and whose prototype inherits Stream.prototype,
// with object-mode streams translated in node_readable.ts (readdirp's
// ReaddirpStream extends it). Other exports keep named boundaries.
import {type JsValue,jsFault} from './core.ts'
import {jsNodeReadable} from './node_readable.ts'
export function jsElectronNodeStreamBinding(name:string):JsValue {
 if(name==='Readable')return jsNodeReadable()
 return jsFault('t2p: node:stream.'+name+' is not translated yet')
}
