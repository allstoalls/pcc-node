'use t2 static'
// node:stream for Electron 44.7.0 run as Node 24.21.0 (the Harness backend):
// Readable is Node 24.21's constructor function `function Readable(options)`,
// whose [[Prototype]] is Stream and whose prototype inherits Stream.prototype,
// with object-mode streams translated in node_readable.ts (readdirp's
// ReaddirpStream extends it). pipeline is a function whose call is a named
// boundary. Other exports keep named boundaries.
import {type JsValue,jsUndefined,jsFault,jsFunctionWithArity,jsFunctionPropertyBoundary} from './core.ts'
import {jsNodeReadable} from './node_readable.ts'
let pipelineValue:JsValue=jsUndefined()
export function jsElectronNodeStreamBinding(name:string):JsValue {
 if(name==='Readable')return jsNodeReadable()
 if(name==='pipeline'){
  if(pipelineValue.kind==='undefined')pipelineValue=jsFunctionPropertyBoundary(jsFunctionWithArity('pipeline',0,(self:JsValue,args:JsValue[]):JsValue=>
   jsFault('t2p: node:stream.pipeline needs the original internal/streams/pipeline')),'node:stream.pipeline',[])
  return pipelineValue
 }
 return jsFault('t2p: node:stream.'+name+' is not translated yet')
}
